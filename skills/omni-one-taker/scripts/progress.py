#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Create, update and read a omni-one-taker progress page (one standalone HTML file)."""
import argparse
import json
import os
import re
import sys
import tempfile
from datetime import datetime
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "progress-template.html"
DATA = re.compile(r'(<script type="application/json" id="data">)(.*?)(</script>)', re.S)
LANES = ("plan", "build", "review", "fix", "finish")
STATUSES = ("대기중", "진행중", "완료", "중단")
CLOSED = ("완료", "중단")
STAGES = ("진행중", "완료", "중단", "계획", "구현", "리뷰", "수정", "마무리")
REVIEWERS = ("Karpathy Agent", "Ponytail Agent", "Impeccable Agent", "E2E Agent")
TEXT = ("title", "stage", "summary", "todo", "blockers")
TODO_KEYS = ("id", "text", "phase", "done", "detail", "verification")
VERIFICATION_KEYS = ("expected", "outcome", "observed", "evidence", "reason")
VERIFICATION_OUTCOMES = ("pending", "passed", "failed", "unverified")


def fail(message):
    raise ValueError(message)


def read(path):
    html = path.read_text(encoding="utf-8")
    match = DATA.search(html)
    if not match:
        fail(f"{path} is not a omni-one-taker progress page")
    return html, match, json.loads(match.group(2))


def write(path, html, match, data):
    encoded = json.dumps(data, ensure_ascii=False, indent=1).replace("<", "\\u003c")  # "</script>" in text must not close the tag
    contents = html[:match.start()] + match.group(1) + "\n" + encoded + "\n" + match.group(3) + html[match.end():]
    fd, temp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.")
    with os.fdopen(fd, "w", encoding="utf-8") as out:
        out.write(contents)
    os.replace(temp, path)


def merge(old, new, key):
    """Update entries whose key matches, append the rest; omitted entries stay."""
    merged = list(old)
    for item in new:
        index = next((i for i, o in enumerate(merged) if key(o) == key(item)), None)
        if index is None:
            merged.append(item)
        else:
            merged[index] = {**merged[index], **item}
    return merged


def merge_todos(task_id, old, patch):
    by_id = {todo["id"]: todo for todo in old}
    for todo in patch:
        todo_id = todo["id"]
        previous = by_id.get(todo_id, {})
        if "verification" in todo:
            verification = todo["verification"]
            label = f"task {task_id} todo {todo_id}: verification"
            if not isinstance(verification, dict):
                fail(f"{label} must be an object")
            unexpected = set(verification) - set(VERIFICATION_KEYS)
            if unexpected:
                fail(f"{label} has unknown fields: {', '.join(sorted(unexpected))}")
            if any(not isinstance(value, str) for value in verification.values()):
                fail(f"{label} fields must be strings")
            prior = previous.get("verification", {})
            prior_outcome = prior.get("outcome", "pending")
            revised = "expected" in verification and verification["expected"] != prior.get("expected")
            restarted = prior_outcome != "pending" and verification.get("outcome", prior_outcome) != prior_outcome
            if revised or restarted:
                # Evidence for a different expectation or outcome cannot complete this case.
                prior = {key: prior[key] for key in ("expected",) if key in prior}
            todo = {**todo, "verification": {**prior, **verification}}
        by_id[todo_id] = {**previous, **todo}
    return list(by_id.values())


def validate_verification(task, todo, run_completed):
    label = f"task {task['id']} todo {todo['id']}: verification"
    case = todo["verification"]
    if not case.get("expected", "").strip():
        fail(f"{label} needs a nonblank expected result")
    outcome = case.get("outcome", "pending")
    if outcome not in VERIFICATION_OUTCOMES:
        fail(f"{label} outcome must be one of: {', '.join(VERIFICATION_OUTCOMES)}")
    fields = {"passed": ("observed", "evidence"), "failed": ("observed",), "unverified": ("reason",)}
    missing = [key for key in fields.get(outcome, ()) if not case.get(key, "").strip()]
    if missing:
        fail(f"{label} outcome {outcome} needs nonblank {', '.join(missing)}")
    if outcome != "passed" and (todo.get("done") or task["status"] == "완료" or run_completed):
        fail(f"{label} must pass with observed result and evidence before completion (outcome: {outcome})")


def apply(data, patch):
    if not isinstance(patch, dict):
        fail("input must be a JSON object")
    unknown = set(patch) - set(TEXT) - {"tasks", "decisions", "reviews"}
    if unknown:
        fail(f"unknown fields: {', '.join(sorted(unknown))}; allowed: {', '.join(TEXT)}, tasks, decisions, reviews")
    for key in ("tasks", "decisions", "reviews"):
        if key in patch and not isinstance(patch[key], list):
            fail(f"{key} must be a list")
    for field in TEXT:
        if field in patch:
            if not isinstance(patch[field], str):
                fail(f"{field} must be a string")
            data[field] = patch[field]
    if "stage" in patch and patch["stage"].partition(" ")[0] not in STAGES:
        fail(f"stage must start with one of {', '.join(STAGES)}; detail may follow after a space, e.g. 수정 (2라운드)")
    for task in patch.get("tasks", []):
        if not isinstance(task, dict) or not isinstance(task.get("id"), str) or not task["id"]:
            fail("each task needs a string id")
        if "lane" in task and task["lane"] not in LANES:
            fail(f"task {task['id']}: lane must be one of {', '.join(LANES)}")
        if "status" in task and task["status"] not in STATUSES:
            fail(f"task {task['id']}: status must be one of {', '.join(STATUSES)}")
        if "after" in task and (not isinstance(task["after"], list) or not all(isinstance(a, str) for a in task["after"])):
            fail(f"task {task['id']}: after must be a list of task ids")
        for field in ("title", "owner", "note", "model", "effort", "current", "blocker", "evidence", "next"):
            if field in task and not isinstance(task[field], str):
                fail(f"task {task['id']}: {field} must be a string")
        if not isinstance(task.get("todos", []), list):
            fail(f"task {task['id']}: todos must be a list")
        for todo in task.get("todos", []):
            if not isinstance(todo, dict) or not isinstance(todo.get("id"), str) or not todo["id"]:
                fail(f"task {task['id']}: each todo needs a string id")
            extra = set(todo) - set(TODO_KEYS)
            if extra:
                fail(f"task {task['id']} todo {todo['id']}: unknown fields: {', '.join(sorted(extra))}; allowed: {', '.join(TODO_KEYS)}")
            if any(f in todo and not isinstance(todo[f], str) for f in ("text", "phase", "detail")) or ("done" in todo and type(todo["done"]) is not bool):
                fail(f"task {task['id']} todo {todo['id']}: text/phase/detail must be strings and done a boolean")
    for decision in patch.get("decisions", []):
        if not isinstance(decision, dict) or not isinstance(decision.get("title"), str):
            fail("each decision needs a string title")
    for review in patch.get("reviews", []):
        if not isinstance(review, dict) or not isinstance(review.get("reviewer"), str) or type(review.get("round")) is not int:
            fail("each review needs an integer round and a string reviewer")
        if review["reviewer"] not in REVIEWERS:
            fail(f"reviewer {review['reviewer']!r} must be exactly one of: {', '.join(REVIEWERS)}")
    now = datetime.now().astimezone().isoformat(timespec="seconds")
    before = {t["id"]: t.get("status") for t in data.get("tasks", [])}
    tasks = data.get("tasks", [])
    for item in patch.get("tasks", []):
        if "todos" in item:
            old = next((t.get("todos", []) for t in tasks if t.get("id") == item["id"]), [])
            item = {**item, "todos": merge_todos(item["id"], old, item["todos"])}
        tasks = merge(tasks, [item], lambda t: t.get("id"))
    data["tasks"] = tasks
    for task in data["tasks"]:
        for todo in task.get("todos", []):
            todo.setdefault("text", todo["id"])
        task.setdefault("lane", "build")
        task.setdefault("status", "대기중")
        task.setdefault("title", task["id"])
        was = before.get(task["id"])  # stamp real changes only: a resent status, or 완료 ↔ 중단, keeps its time
        if task["status"] == "진행중" and was != "진행중":
            task["started"] = now
            task.pop("finished", None)
        elif task["status"] in CLOSED and was not in CLOSED:
            task["finished"] = now
    data["decisions"] = merge(data.get("decisions", []), patch.get("decisions", []), lambda d: d.get("title", "").strip())
    data["reviews"] = merge(data.get("reviews", []), patch.get("reviews", []), lambda r: (r.get("round"), r.get("reviewer")))
    ids = {t["id"] for t in data["tasks"]}
    dangling = sorted({a for t in data["tasks"] for a in t.get("after", []) if a not in ids})
    if dangling:
        fail(f"after refers to unknown task ids: {', '.join(dangling)}")
    still_open = [t["id"] for t in data["tasks"] if t["status"] not in CLOSED]
    finish = [t for t in data["tasks"] if t["lane"] == "finish"]
    word = data.get("stage", "").partition(" ")[0]
    if word == "완료" and still_open:
        fail(f"stage 완료 but tasks are still open: {', '.join(still_open)}; set them to 완료 or 중단, "
             "or send the current stage instead (e.g. 수정)")
    # only the patch that closes the last finish task ends the run, so a later stage change (a reopened run) is kept
    closing = any(t["status"] in CLOSED and t["status"] != before.get(t["id"]) for t in finish)
    if word != "중단" and closing and all(t["status"] in CLOSED for t in finish) and any(t["status"] == "완료" for t in finish):
        if still_open:
            fail(f"closing the finish task ends the run, but these tasks are still open: {', '.join(still_open)}; "
                 "set them to 완료 or 중단 first")
        if word != "완료":
            data["stage"] = "완료"
    # same rule and messages as TaskReporter server/progress.ts: a missing done counts as unfinished
    run_completed = data.get("stage", "").partition(" ")[0] == "완료"
    unfinished = []
    for task in data["tasks"]:
        todos = []
        for todo in task.get("todos", []):
            if "verification" in todo:
                validate_verification(task, todo, run_completed)
            if todo.get("done") is not True:
                todos.append(todo["id"])
        if todos and task["status"] == "완료":
            fail(f"task {task['id']}: unfinished TODOs: {', '.join(todos)}")
        if todos:
            unfinished.append(f"{task['id']}: {', '.join(todos)}")
    if run_completed and unfinished:
        fail(f"run stage 완료 has unfinished TODOs: {'; '.join(unfinished)}; resolve them or interrupt the run")
    data["updated"] = now
    return data


def status(data, path):
    tasks = data.get("tasks", [])
    return {"page": str(path), "updated": data.get("updated"), "stage": data.get("stage"),
            "todo": data.get("todo"), "blockers": data.get("blockers"),
            "tasks": {s: [t["id"] for t in tasks if t["status"] == s] for s in STATUSES},
            "reviews": [f"R{r['round']} {r['reviewer']}: {r.get('verdict', '?')}" for r in data.get("reviews", [])]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("init", "update", "status"))
    parser.add_argument("page", type=Path)
    parser.add_argument("--title", help="init: run title")
    parser.add_argument("--input", help="update: JSON patch file, or - for stdin")
    args = parser.parse_args()
    path = args.page.resolve()
    try:
        if args.command == "init":
            if path.exists():
                fail(f"{path} already exists; use update")
            path.parent.mkdir(parents=True, exist_ok=True)
            html = TEMPLATE.read_text(encoding="utf-8")
            data = apply({"path": str(path)}, {"title": args.title or path.stem, "stage": "진행중", "summary": "", "todo": "없음", "blockers": "없음"})
            write(path, html, DATA.search(html), data)
        else:
            data = read(path)[2]
            if args.command == "update":
                if not args.input:
                    fail("update needs --input")
                raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8")
                data = apply(data, json.loads(raw))
                html = TEMPLATE.read_text(encoding="utf-8")  # a page made by an older version gets the current UI
                write(path, html, DATA.search(html), data)
        print(json.dumps(status(data, path), ensure_ascii=False))
        return 0
    except (OSError, ValueError) as error:  # json.JSONDecodeError is a ValueError
        print(f"progress.py: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
