# Task Tracker

A minimal command-line task manager. Requires Python 3.6+, no external packages.

## Usage

```bash
python main.py list                                  # List all tasks
python main.py add "Buy groceries"                   # Add a normal-priority task
python main.py add "Fix production bug" --priority high   # Add a high-priority task
python main.py done <id>                             # Mark a task complete
python main.py delete <id>                           # Delete a task
```

## Priority levels

Tasks have a priority of `low`, `normal` (default), or `high`, shown in the task list.

## Files

| File | Purpose |
|------|---------|
| `tasks.py` | `Task` data class and `TaskStore` (persistence) |
| `display.py` | Formatting functions for terminal output |
| `commands.py` | Command handlers (`cmd_list`, `cmd_add`, etc.) |
| `main.py` | CLI entry point and argument parsing |
