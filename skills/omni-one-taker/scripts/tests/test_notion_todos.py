import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
from notion_todos import label_hash, project  # noqa: E402


class NotionTodoTests(unittest.TestCase):
    def cli(self, script, *args, payload=None):
        return subprocess.run(
            [sys.executable, str(SCRIPTS / script), *args],
            input=json.dumps(payload) if payload is not None else None,
            capture_output=True, text=True,
        )

    def test_first_empty_run_does_not_fabricate_checklist(self):
        result = project("office:run1", [
            {"id": "A", "title": "계획", "status": "완료"},
            {"id": "B", "title": "검증", "todos": []},
        ])
        self.assertEqual(result["items"], [])
        self.assertEqual(result["missing_text"], [])
        self.assertRegex(result["run_marker"], r"^omni-run-[a-f0-9]{12}$")

    def test_checkboxes_use_actual_actions_even_with_duplicate_text(self):
        tasks = [
            {"id": "A", "status": "완료", "todos": [
                {"id": "1", "text": "환불 CSV 대조", "done": False},
                {"id": "2", "text": "환불 CSV 대조", "done": True},
            ]},
            {"id": "B", "status": "진행중", "todos": [
                {"id": "1", "text": "환불 CSV 대조", "done": True},
            ]},
        ]
        result = project("office:run1", tasks)
        items = result["items"]
        self.assertEqual([item["done"] for item in items], [False, True, True])
        self.assertEqual(len({item["key"] for item in items}), 3)
        self.assertRegex(items[0]["markdown"], r'^- \[ \] 환불 CSV 대조 <span color="gray">A/1·[a-f0-9]{6}</span>$')
        self.assertRegex(items[1]["markdown"], r'^- \[x\] 환불 CSV 대조 <span color="gray">A/2·[a-f0-9]{6}</span>$')
        self.assertNotIn(label_hash("환불 CSV 대조"), items[0]["markdown"])
        self.assertEqual(
            result["tracking_markdown"],
            f'<toggle heading="h4">\n동기화 기록\n\n`{result["run_marker"]}`\n\n'
            + "\n".join(item["metadata"] for item in items)
            + "\n</toggle>",
        )
        self.assertEqual(result, project("office:run1", tasks))
        other_run = project("office:run2", tasks)
        self.assertNotEqual(result["run_marker"], other_run["run_marker"])
        self.assertTrue({item["reference"] for item in items}.isdisjoint(
            item["reference"] for item in other_run["items"]
        ))

    def test_resume_rename_stop_and_reopen_keep_keys_and_guard_human_titles(self):
        def from_readback(text, done=False, stopped=False):
            return project("office:run1", [
                {"id": "A", "todos": [{"id": "1", "text": text, "done": done}]},
            ], stopped)["items"][0]

        original = from_readback("CSV 대조")
        renamed = from_readback("환불 [CSV] 대조", done=True)
        stopped = from_readback("환불 [CSV] 대조", stopped=True)
        reopened = from_readback("환불 [CSV] 대조")
        self.assertEqual({item["key"] for item in (original, renamed, stopped, reopened)}, {original["key"]})
        self.assertEqual(
            {item["reference"] for item in (original, renamed, stopped, reopened)},
            {original["reference"]},
        )
        self.assertRegex(original["reference"], r"^A/1·[a-f0-9]{6}$")
        self.assertIn(label_hash("CSV 대조"), original["metadata"])
        self.assertNotIn(label_hash("CSV 대조 (민지 확인 필요)"), original["metadata"])
        self.assertEqual(reopened["metadata"], renamed["metadata"])
        self.assertFalse(stopped["done"])
        self.assertIn("(중단)", stopped["label"])
        self.assertNotIn("(중단)", reopened["label"])
        self.assertIn(r"\[CSV\]", renamed["markdown"])
        self.assertEqual(from_readback("환불 [CSV] 대조", done=True, stopped=True), renamed)

    def test_reject_duplicate_identity_and_omit_missing_text(self):
        result = project("office:run1", [{"id": "A", "todos": [
            {"id": "실제 검증", "text": "실제 검증"},
            {"id": "omitted"},
            {"id": "blank", "text": " "},
        ]}])
        self.assertEqual([item["label"] for item in result["items"]], ["실제 검증"])
        self.assertRegex(result["items"][0]["reference"], r"^#[a-f0-9]{12}$")
        self.assertEqual([row["todo_id"] for row in result["missing_text"]], ["omitted", "blank"])
        with self.assertRaisesRegex(ValueError, "duplicate todo ID"):
            project("office:run1", [{"id": "A", "todos": [{"id": "1"}, {"id": "1"}]}])

    def test_office_readback_shapes_require_exact_run_id(self):
        state = {"tasks": [{"id": "A", "todos": [{"id": "1", "text": "CSV 대조"}]}]}
        for payload in ({"run_id": "r1", **state}, {"run_id": "r1", "state": state}):
            response = self.cli("notion_todos.py", "--office", "r1", payload=payload)
            self.assertEqual(response.returncode, 0, response.stderr)
            self.assertEqual(json.loads(response.stdout)["items"][0]["label"], "CSV 대조")
        wrong = self.cli("notion_todos.py", "--office", "other", payload=payload)
        self.assertNotEqual(wrong.returncode, 0)
        self.assertIn("does not match the selected run", wrong.stderr)
        self.assertEqual(wrong.stdout, "")

    def test_html_reports_only_persisted_items_and_does_not_write(self):
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "work.html"
            self.assertEqual(self.cli("progress.py", "init", str(page)).returncode, 0)
            response = self.cli("notion_todos.py", "--html", str(page))
            self.assertEqual(response.returncode, 0, response.stderr)
            self.assertEqual(json.loads(response.stdout)["items"], [])

            result = self.cli("progress.py", "update", str(page), "--input", "-", payload={
                "todo": "사용자 결정",
                "tasks": [{"id": "A", "title": "검증 카드", "todos": [
                    {"id": "1", "text": "화면과 CSV 환불액 대조", "done": True},
                ]}],
            })
            self.assertEqual(result.returncode, 0, result.stderr)
            original_html = page.read_bytes()
            response = self.cli("notion_todos.py", "--html", str(page))
            self.assertEqual(response.returncode, 0, response.stderr)
            self.assertEqual(page.read_bytes(), original_html)
            self.assertEqual(json.loads(response.stdout)["items"][0]["label"], "화면과 CSV 환불액 대조")
            self.assertNotIn("검증 카드", response.stdout)
            self.assertNotIn("사용자 결정", response.stdout)


if __name__ == "__main__":
    unittest.main()
