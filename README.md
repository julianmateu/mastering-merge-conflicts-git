# Task Tracker

A minimal command-line task manager. Requires Python 3.6+, no external packages.

## Usage

```bash
python main.py list                                  # List all tasks
python main.py add "Buy groceries"                   # Add a task
python main.py add "Submit report" --due 2025-12-31  # Add a task with due date
python main.py done <id>                             # Mark a task complete
python main.py delete <id>                           # Delete a task
```

## Files

| File | Purpose |
|------|---------|
| `tasks.py` | `Task` data class and `TaskStore` (persistence) |
| `display.py` | Formatting functions for terminal output |
| `commands.py` | Command handlers (`cmd_list`, `cmd_add`, etc.) |
| `main.py` | CLI entry point and argument parsing |
