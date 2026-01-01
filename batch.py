"""Batch operations for task-tracker (work in progress)."""
from tasks import TaskStore


def complete_all(store: TaskStore) -> int:
    count = 0
    for task in store.get_all():
        if not task.done:
            store.complete_task(task.id)
            count += 1
    return count


def delete_done(store: TaskStore) -> int:
    count = 0
    for task in list(store.get_all()):
        if task.done:
            store.delete_task(task.id)
            count += 1
    return count
