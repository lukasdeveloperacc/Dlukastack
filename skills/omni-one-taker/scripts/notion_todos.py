#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Project confirmed report TODOs to Notion Markdown without writing either source."""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

from progress import read


def fingerprint(*parts):
    encoded = json.dumps(parts, ensure_ascii=False, separators=(",", ":")).encode()
    return hashlib.sha256(encoded).hexdigest()


def plain_text(text):
    return " ".join(text.split())


def label_hash(label):
    return fingerprint(plain_text(label))[:8]


def item_reference(task_id, todo_id, key, run_key):
    reference = f"{task_id}/{todo_id}"
    if re.fullmatch(r"[A-Za-z0-9_-]+/[A-Za-z0-9_-]+", reference) and len(reference) <= 16:
        return f"{reference}·{run_key[:6]}"
    return f"#{key}"


def project(source, tasks, stopped=False):
    if not isinstance(tasks, list):
        raise ValueError("the confirmed run must contain a tasks list")
    items = []
    missing_text = []
    seen_tasks = set()
    seen_items = set()
    run_key = fingerprint(source)[:12]
    for task in tasks:
        task_id = task.get("id")
        if not isinstance(task_id, str) or not task_id.strip() or task_id in seen_tasks:
            raise ValueError("task IDs must be present and unique")
        seen_tasks.add(task_id)
        todos = task.get("todos", [])
        if not isinstance(todos, list):
            raise ValueError(f"task {task_id}: todos must be a list")
        for todo in todos:
            todo_id = todo.get("id")
            if not isinstance(todo_id, str) or not todo_id.strip():
                raise ValueError(f"task {task_id}: todo ID is missing")
            key = fingerprint(source, task_id, todo_id)[:12]
            if key in seen_items:
                raise ValueError(f"task {task_id}: duplicate todo ID {todo_id}")
            seen_items.add(key)

            raw_text = todo.get("text")
            label = plain_text(raw_text) if isinstance(raw_text, str) else ""
            if not label:
                missing_text.append({"task_id": task_id, "todo_id": todo_id})
                continue
            done = todo.get("done", False)
            if not isinstance(done, bool):
                raise ValueError(f"task {task_id}: todo {todo_id} done must be a boolean")
            if not done and (stopped or task.get("status") == "중단"):
                label += " (중단)"
            reference = item_reference(task_id, todo_id, key, run_key)
            escaped = re.sub(r"([\\`*_~\[\]<>&])", r"\\\1", label)
            checkbox = "[x]" if done else "[ ]"
            items.append({
                "key": key,
                "label": label,
                "done": done,
                "reference": reference,
                "metadata": f"- `{reference} {label_hash(label)}`",
                "markdown": f'- {checkbox} {escaped} <span color="gray">{reference}</span>',
            })
    run_marker = f"omni-run-{run_key}"
    metadata = [f'<toggle heading="h4">\n동기화 기록\n\n`{run_marker}`']
    if items:
        metadata.append("\n".join(item["metadata"] for item in items))
    return {
        "run_marker": run_marker,
        "tracking_markdown": "\n\n".join(metadata) + "\n</toggle>",
        "items": items,
        "missing_text": missing_text,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    inputs = parser.add_mutually_exclusive_group(required=True)
    inputs.add_argument("--office", metavar="RUN_ID", help="read the confirmed Office run object from stdin")
    inputs.add_argument("--html", type=Path, metavar="PAGE", help="read the selected saved HTML progress page")
    inputs.add_argument("--label", help="fingerprint the visible text of a fetched Notion checkbox")
    args = parser.parse_args()

    if args.label is not None:
        print(label_hash(args.label))
        return
    try:
        if args.office is not None:
            run = json.load(sys.stdin)
            if not args.office.strip() or run.get("run_id") != args.office:
                raise ValueError("Office readback run ID does not match the selected run")
            source = f"office:{args.office}"
            state = run.get("state") or {}
            tasks = state.get("tasks", run.get("tasks"))
            stage = state.get("stage") or run.get("stage") or ""
        else:
            page = args.html.resolve()
            _, _, state = read(page)
            if state.get("path") != str(page):
                raise ValueError("HTML readback path does not match the selected progress page")
            source = f"html:{page}"
            tasks = state.get("tasks", [])
            stage = state.get("stage") or ""
        result = project(source, tasks, stage.split(maxsplit=1)[:1] == ["중단"])
    except (AttributeError, OSError, ValueError) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
