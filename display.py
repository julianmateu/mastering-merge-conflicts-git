def format_task(task):
    status = "[x]" if task.done else "[ ]"
    due = f"  (due: {task.due_date})" if getattr(task, "due_date", None) else ""
    return f"  {status} [{task.id}] {task.title}{due}"


def format_task_list(tasks):
    if not tasks:
        return "No tasks yet. Add one with: python main.py add \"Task title\""
    total = len(tasks)
    pending = sum(1 for t in tasks if not t.done)
    overdue = sum(1 for t in tasks if not t.done and getattr(t, "due_date", None))
    lines = [f"Tasks: {total} total, {pending} pending ({overdue} with due dates)"]
    lines.append("-" * 40)
    for task in tasks:
        lines.append(format_task(task))
    return "\n".join(lines)


def format_added(task):
    due = getattr(task, "due_date", None)
    due_msg = f", due {due}" if due else ""
    return f"Added [{task.id}]{due_msg}: {task.title}"


def format_completed(task):
    return f"Done  [{task.id}]: {task.title}"


def format_deleted(task):
    return f"Removed [{task.id}]: {task.title}"


def format_error(message):
    return f"Error: {message}"
