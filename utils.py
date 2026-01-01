def humanize(n):
    return f"{n} task" if n == 1 else f"{n} tasks"


def summarize(tasks):
    return humanize(len(tasks))
