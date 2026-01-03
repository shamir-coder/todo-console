# Todo Service API Contract

## Overview
This document defines the API contract for the Todo Service, which provides business logic for todo operations.

## Methods

### add_todo(title: str) -> Todo
- **Purpose**: Creates a new todo item
- **Parameters**: 
  - title (str): The description of the todo item (required)
- **Returns**: Todo object with id, title, completed status, and creation timestamp
- **Errors**: 
  - ValueError if title is empty or None

### get_todo(todo_id: int) -> Todo
- **Purpose**: Retrieves a todo by its ID
- **Parameters**: 
  - todo_id (int): The unique identifier of the todo
- **Returns**: Todo object
- **Errors**: 
  - ValueError if todo with given ID doesn't exist

### get_all_todos() -> List[Todo]
- **Purpose**: Retrieves all todos
- **Parameters**: None
- **Returns**: List of Todo objects

### update_todo(todo_id: int, title: str = None) -> Todo
- **Purpose**: Updates properties of an existing todo
- **Parameters**: 
  - todo_id (int): The unique identifier of the todo
  - title (str, optional): New title for the todo
- **Returns**: Updated Todo object
- **Errors**: 
  - ValueError if todo with given ID doesn't exist
  - ValueError if title is empty

### delete_todo(todo_id: int) -> bool
- **Purpose**: Removes a todo by its ID
- **Parameters**: 
  - todo_id (int): The unique identifier of the todo
- **Returns**: True if todo was deleted, False otherwise
- **Errors**: 
  - ValueError if todo with given ID doesn't exist

### mark_complete(todo_id: int) -> Todo
- **Purpose**: Marks a todo as complete
- **Parameters**: 
  - todo_id (int): The unique identifier of the todo
- **Returns**: Updated Todo object
- **Errors**: 
  - ValueError if todo with given ID doesn't exist

### mark_incomplete(todo_id: int) -> Todo
- **Purpose**: Marks a todo as incomplete
- **Parameters**: 
  - todo_id (int): The unique identifier of the todo
- **Returns**: Updated Todo object
- **Errors**: 
  - ValueError if todo with given ID doesn't exist