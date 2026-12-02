"""Remember the active Notion Task in this worktree's private Git directory."""

import argparse
import fcntl
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import urlsplit
from uuid import UUID


def canonical(url):
    parts = urlsplit(url)
    if parts.scheme == "https" and parts.netloc in {"notion.so", "www.notion.so", "app.notion.com", "www.notion.com", "notion.com"}:
        slug = parts.path.rstrip("/").rsplit("/", 1)[-1]
        match = re.search(r"(?:^|-)([0-9a-f]{32}|[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12})$", slug, re.I)
        if match:
            return "https://www.notion.so/" + UUID(match[1]).hex
    raise ValueError("Expected a Notion page URL with a page ID")


def state_path(cwd):
    git = subprocess.run(["git", "rev-parse", "--absolute-git-dir"], cwd=cwd,
                         capture_output=True, text=True, check=True)
    return Path(git.stdout.rstrip("\n")) / "lukas-work-task"


def current(path):
    try:
        return canonical(path.read_text().strip())
    except FileNotFoundError:
        return None


def main():
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="action", required=True)
    for name in ("remember", "clear"):
        commands.add_parser(name).add_argument("url")
    commands.add_parser("show")
    commands.add_parser("session-start")
    args = parser.parse_args()
    if args.action == "session-start":
        context = []
        if os.environ.get("DLUKASTACK_THEGAME_INTAKE") == "1":
            context.append(
                "이 세션에서는 사용자가 TheGame 자동 질문 모드를 켰습니다. "
                "소속이 정해지지 않은 새 구현·수정·조사 요청만 본작업 전에 한 번 "
                "‘이번 작업을 TheGame 업무로 기록할까요?’라고 묻고 답을 기다리세요. "
                "동의하면 이 작업의 TheGame 추적을 시작하고, 거절하면 원래 요청을 진행하세요. "
                "소속이나 추적 대상이 명시된 요청과 기존 업무의 재개·조회·마감에는 질문을 생략하세요."
            )
        url = None
        try:
            payload = json.load(sys.stdin)
            cwd = payload.get("cwd") if isinstance(payload, dict) else None
            if isinstance(cwd, str) and os.path.isabs(cwd):
                url = current(state_path(cwd))
        except (OSError, ValueError, subprocess.CalledProcessError):
            pass
        if url:
            context.append(
                f"TheGame 업무 재개 후보: {url}. "
                "사용자가 현재 요청에서 이 Task의 재개나 마감을 요청한 경우에만 thegame-work-task 스킬로 확인하세요. "
                "새 작업은 현재 요청에 확인된 소속과 추적 범위를 따르세요."
            )
        if context:
            print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": "\n".join(context)}}, ensure_ascii=False))
        return
    path = state_path(None)
    if args.action == "show":
        url = current(path)
        if url:
            print(url)
        return
    url = canonical(args.url)
    with path.with_suffix(".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        active = current(path)
        if active and active != url:
            raise ValueError(f"Another Task is active: {active}")
        if args.action == "clear":
            if active:
                path.unlink()
        elif not active:
            with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as out:
                out.write(url + "\n")
            os.replace(out.name, path)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        sys.exit(str(exc))
