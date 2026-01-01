import argparse
import sys

from tasks import TaskStore
from commands import cmd_list, cmd_add, cmd_done, cmd_delete


def build_parser():
    parser = argparse.ArgumentParser(
        prog="task-tracker",
        description="A simple command-line task tracker.",
    )
    sub = parser.add_subparsers(dest="command", metavar="COMMAND")

    sub.add_parser("list", help="List all tasks")

    p_add = sub.add_parser("add", help="Add a new task")
    p_add.add_argument("title", help='Task title (quote it: "Buy milk")')
    p_add.add_argument(
        "--due", metavar="DATE", dest="due_date",
        help="Due date in YYYY-MM-DD format (e.g. --due 2025-12-31)"
    )

    p_done = sub.add_parser("done", help="Mark a task as complete")
    p_done.add_argument("id", help="Task ID (shown in brackets)")

    p_del = sub.add_parser("delete", help="Delete a task")
    p_del.add_argument("id", help="Task ID (shown in brackets)")

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        sys.exit(0)

    store = TaskStore()

    if args.command == "list":
        cmd_list(store)
    elif args.command == "add":
        cmd_add(store, args.title, due_date=args.due_date)
    elif args.command == "done":
        cmd_done(store, args.id)
    elif args.command == "delete":
        cmd_delete(store, args.id)


if __name__ == "__main__":
    main()
