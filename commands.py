from tasks import TaskStore
from display import (
    format_task_list,
    format_added,
    format_completed,
    format_deleted,
    format_error,
)


def cmd_list(store: TaskStore) -> None:
    print(format_task_list(store.get_all()))


def cmd_add(store: TaskStore, title: str, priority: str = "normal") -> None:
    try:
        task = store.create_task(title, priority=priority)
        print(format_added(task))
    except ValueError as e:
        print(format_error(str(e)))


def cmd_done(store: TaskStore, task_id: str) -> None:
    try:
        task = store.complete_task(task_id)
        print(format_completed(task))
    except ValueError as e:
        print(format_error(str(e)))


def cmd_delete(store: TaskStore, task_id: str) -> None:
    try:
        task = store.delete_task(task_id)
        print(format_deleted(task))
    except ValueError as e:
        print(format_error(str(e)))
