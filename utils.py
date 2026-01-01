def humanize(n):
    return f"{n} task" if n == 1 else f"{n} tasks"


def summarize(tasks):
    return humanize(len(tasks))


def batch_humanize(groups):
    return ", ".join(humanize(n) for n in groups)
