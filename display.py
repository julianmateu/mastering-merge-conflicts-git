def format_task(task):
    status = "DONE" if task.done else "TODO"
    return f"  {status} [{task.id}] {task.title}"


def format_task_list(tasks):
    if not tasks:
        return "No tasks yet. Add one with: python main.py add \"Task title\""
    total = len(tasks)
    pending = sum(1 for t in tasks if not t.done)
    lines = [f"Tasks: {total} total, {pending} pending"]
    lines.append("-" * 40)
    for task in tasks:
        lines.append(format_task(task))
    return "\n".join(lines)


def format_added(task):
    return f"Added [{task.id}]: {task.title}"


def format_completed(task):
    return f"Done  [{task.id}]: {task.title}"


def format_deleted(task):
    return f"Removed [{task.id}]: {task.title}"


def format_error(message):
    return f"Error: {message}"
