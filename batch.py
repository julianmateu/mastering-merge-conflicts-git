"""Batch operations for task-tracker."""
from tasks import TaskStore


def complete_all(store: TaskStore) -> int:
    """Mark every pending task complete; return how many changed."""
    count = 0
    for task in store.get_all():
        if not task.done:
            store.complete_task(task.id)
            count += 1
    return count


def delete_done(store: TaskStore) -> int:
    """Remove every completed task; return how many were removed."""
    count = 0
    for task in list(store.get_all()):
        if task.done:
            store.delete_task(task.id)
            count += 1
    return count
