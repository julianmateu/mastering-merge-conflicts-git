def humanize(n):
    return f"{n} task" if n == 1 else f"{n} tasks"


def summarize(tasks):
    if not tasks:
        return "no tasks"
    return humanize(len(tasks))
