# Todo Console Application

A simple in-memory todo console application written in Python. This application allows users to add, view, update, delete, and mark todos as complete/incomplete through a command-line interface.

## Features

- Add new todo items
- View all todo items
- Update existing todo items
- Delete todo items
- Mark todos as complete/incomplete
- In-memory storage (no persistence)

## Prerequisites

- Python 3.13+
- UV package manager (optional, for dependency management)

## Installation

1. Clone the repository
2. Navigate to the project directory
3. Install dependencies (if any): `uv sync` (or `pip install -r requirements.txt` if using pip)

## Usage

### Running the Application
Execute the main application file:
```bash
python src/main.py
```

### Available Commands
- `add "todo description"` - Add a new todo
- `list` - View all todos
- `update <id> "new description"` - Update a todo
- `delete <id>` - Delete a todo
- `complete <id>` - Mark a todo as complete
- `incomplete <id>` - Mark a todo as incomplete
- `help` - Show available commands
- `quit` or `exit` - Exit the application

### Example Usage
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

## Project Structure

```
src/
├── models/
│   └── todo.py          # Todo model definition
├── services/
│   └── todo_service.py  # Business logic for todo operations
├── cli/
│   └── todo_cli.py      # Command-line interface
└── main.py              # Application entry point

tests/
├── unit/
│   ├── test_todo.py     # Unit tests for Todo model
│   └── test_todo_service.py  # Unit tests for TodoService
├── integration/
│   └── test_cli.py      # Integration tests for CLI
└── conftest.py          # Test configuration
```

## Development

To run tests:
```bash
python -m pytest
```

## License

This project is licensed under the MIT License."# todo-console" 
