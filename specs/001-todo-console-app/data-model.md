# Data Model: Todo Console Application

## Todo Entity

### Fields
- **id**: int (unique identifier, auto-generated)
- **title**: str (required, the todo description)
- **completed**: bool (default: False, completion status)
- **created_at**: datetime (timestamp when todo was created)

### Validation Rules
- Title must not be empty or None
- ID must be unique within the application
- ID must be a positive integer

### State Transitions
- New Todo: `completed = False` by default
- Toggle Complete: `completed = not completed`

## TodoList Collection

### Responsibilities
- Store and manage multiple Todo items
- Provide methods for adding, removing, updating, and viewing todos
- Ensure ID uniqueness across all todos

### Methods
- `add_todo(title: str) -> Todo`: Creates and adds a new todo
- `get_todo(todo_id: int) -> Todo`: Retrieves a todo by ID
- `get_all_todos() -> List[Todo]`: Returns all todos
- `update_todo(todo_id: int, title: str = None) -> Todo`: Updates a todo's properties
- `delete_todo(todo_id: int) -> bool`: Removes a todo by ID
- `mark_complete(todo_id: int) -> Todo`: Marks a todo as complete
- `mark_incomplete(todo_id: int) -> Todo`: Marks a todo as incomplete