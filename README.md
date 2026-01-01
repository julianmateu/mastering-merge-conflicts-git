# Task Tracker

A minimal command-line task manager. Requires Python 3.6+ and no external packages.

## Python

- **Windows:** install Python 3 from python.org and tick "Add Python to PATH".
  Use the `python` command (or the `py` launcher).
- **macOS / Linux:** Python 3 is usually already present. If `python` is not
  found, use `python3` instead - the commands are otherwise identical.

## Usage

```bash
python main.py list                     # List all tasks
python main.py add "Buy groceries"      # Add a task
python main.py done <id>                # Mark a task complete
python main.py delete <id>              # Delete a task
```

Task IDs are sequential and zero-padded (00000001, 00000002, ...).

## Tests

Run the suite with Python's built-in test runner - no packages to install:

```bash
python -m unittest discover -s tests
```

## Files

| File | Purpose |
|------|---------|
| `tasks.py` | `Task` data class and `TaskStore` (persistence) |
| `display.py` | Formatting functions for terminal output |
| `commands.py` | Command handlers (`cmd_list`, `cmd_add`, etc.) |
| `main.py` | CLI entry point and argument parsing |
| `tests/` | Test suite - run `python -m unittest discover -s tests` (no install needed) |
