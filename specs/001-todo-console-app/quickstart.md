# Quickstart Guide: Todo Console Application

## Prerequisites
- Python 3.13+ installed
- UV package manager installed (though no external dependencies required for this application)

## Setup
1. Clone the repository
2. Navigate to the project directory
3. Install dependencies: `uv sync` (or `pip install -r requirements.txt` if using pip)

## Running the Application
Execute the main application file:
```bash
python src/main.py
```

## Available Commands
- `add "todo description"` - Add a new todo
- `list` - View all todos
- `update <id> "new description"` - Update a todo
- `delete <id>` - Delete a todo
- `complete <id>` - Mark a todo as complete
- `incomplete <id>` - Mark a todo as incomplete
- `help` - Show available commands
- `quit` or `exit` - Exit the application

## Example Usage
```
> add "Buy groceries"
Added todo: Buy groceries (ID: 1)

> add "Walk the dog"
Added todo: Walk the dog (ID: 2)

> list
1. [ ] Buy groceries
2. [ ] Walk the dog

> complete 1
Todo 1 marked as complete

> list
1. [x] Buy groceries
2. [ ] Walk the dog

> quit
```