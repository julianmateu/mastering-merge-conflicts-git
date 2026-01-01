import json
from datetime import datetime


class Task:
    def __init__(self, id, title, done=False, created_at=None, due_date=None):
        self.id = id
        self.title = title
        self.done = done
        self.created_at = created_at or datetime.now().isoformat()
        self.due_date = due_date

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "done": self.done,
            "created_at": self.created_at,
            "due_date": self.due_date,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(**data)


class TaskStore:
    def __init__(self, path="tasks.json"):
        self.path = path
        self._tasks = []
        self._load()

    def add_task(self, title, due_date=None):
        task = Task(self._next_id(), title, due_date=due_date)
        self._tasks.append(task)
        self._save()
        return task

    def _next_id(self):
        nums = [int(t.id) for t in self._tasks if t.id.isdigit()]
        return f"{(max(nums) + 1) if nums else 1:08d}"

    def complete_task(self, task_id):
        task = self._find(task_id)
        task.done = True
        self._save()
        return task

    def delete_task(self, task_id):
        task = self._find(task_id)
        self._tasks.remove(task)
        self._save()
        return task

    def get_all(self):
        return list(self._tasks)

    def _find(self, task_id):
        for task in self._tasks:
            if task.id == task_id:
                return task
        raise ValueError(f"No task with id {task_id!r}")

    def _load(self):
        try:
            with open(self.path) as f:
                self._tasks = [Task.from_dict(t) for t in json.load(f)]
        except FileNotFoundError:
            self._tasks = []

    def _save(self):
        with open(self.path, "w") as f:
            json.dump([t.to_dict() for t in self._tasks], f, indent=2)
