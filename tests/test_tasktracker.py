"""Tests for task-tracker v1.0.

Standard-library unittest - nothing to install. Run from the project root:

    python -m unittest discover -s tests

(They also run under pytest if you happen to have it, but the course uses
unittest so no packages are required.)
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from tasks import Task, TaskStore  # noqa: E402
from display import (  # noqa: E402
    format_task,
    format_task_list,
    format_added,
    format_completed,
    format_deleted,
    format_error,
)


class TaskStoreTests(unittest.TestCase):
    def setUp(self):
        fd, self.path = tempfile.mkstemp(suffix=".json")
        os.close(fd)
        os.remove(self.path)
        self.store = TaskStore(path=self.path)

    def tearDown(self):
        if os.path.exists(self.path):
            os.remove(self.path)

    def test_add_task_returns_task_with_id_and_title(self):
        task = self.store.add_task("Write tests")
        self.assertEqual(task.title, "Write tests")
        self.assertEqual(len(task.id), 8)
        self.assertFalse(task.done)
        self.assertEqual(len(self.store.get_all()), 1)

    def test_add_task_persists_across_reload(self):
        added = self.store.add_task("Persist me")
        reloaded = TaskStore(path=self.path)
        tasks = reloaded.get_all()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].id, added.id)
        self.assertEqual(tasks[0].title, "Persist me")

    def test_complete_task_marks_done(self):
        task = self.store.add_task("Finish me")
        self.store.complete_task(task.id)
        self.assertTrue(TaskStore(path=self.path).get_all()[0].done)

    def test_delete_task_removes_it(self):
        task = self.store.add_task("Delete me")
        self.store.delete_task(task.id)
        self.assertEqual(self.store.get_all(), [])

    def test_unknown_id_raises_value_error(self):
        with self.assertRaises(ValueError):
            self.store.complete_task("deadbeef")
        with self.assertRaises(ValueError):
            self.store.delete_task("deadbeef")


class FormattingTests(unittest.TestCase):
    def test_format_task_pending_uses_open_marker(self):
        line = format_task(Task("00000001", "Buy milk"))
        self.assertIn("[ ]", line)
        self.assertIn("[00000001]", line)
        self.assertIn("Buy milk", line)

    def test_format_task_done_uses_x_marker(self):
        line = format_task(Task("00000001", "Buy milk", done=True))
        self.assertIn("[x]", line)

    def test_format_task_list_header_counts_total_and_pending(self):
        tasks = [
            Task("00000001", "one"),
            Task("00000002", "two", done=True),
        ]
        out = format_task_list(tasks)
        self.assertIn("Tasks: 2 total, 1 pending", out)

    def test_format_task_list_empty_prompts_to_add(self):
        out = format_task_list([])
        self.assertIn("No tasks yet", out)

    def test_message_helpers(self):
        t = Task("00000001", "Ship it")
        self.assertEqual(format_added(t), "Added [00000001]: Ship it")
        self.assertEqual(format_completed(t), "Done  [00000001]: Ship it")
        self.assertEqual(format_deleted(t), "Removed [00000001]: Ship it")
        self.assertEqual(format_error("boom"), "Error: boom")


if __name__ == "__main__":
    unittest.main()
