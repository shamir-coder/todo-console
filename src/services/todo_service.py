from typing import List, Optional
from datetime import datetime
from ..models.todo import Todo


class TodoService:
    """
    Implements all business logic for todo operations.
    Manages the collection of todos in memory.
    """
    
    def __init__(self):
        """
        Initializes the service with an empty todo collection.
        """
        self._todos: List[Todo] = []
        self._next_id = 1
    
    def _get_next_id(self) -> int:
        """
        Generates the next unique ID for a new todo.
        """
        next_id = self._next_id
        self._next_id += 1
        return next_id
    
    def _find_todo_index(self, todo_id: int) -> int:
        """
        Finds the index of a todo by its ID.
        Raises ValueError if the todo doesn't exist.
        """
        for i, todo in enumerate(self._todos):
            if todo.id == todo_id:
                return i
        raise ValueError(f"Todo with ID {todo_id} does not exist")
    
    def add_todo(self, title: str) -> Todo:
        """
        Creates and adds a new todo.
        
        Args:
            title (str): The description of the todo item (required)
            
        Returns:
            Todo: Todo object with id, title, completed status, and creation timestamp
            
        Raises:
            ValueError: If title is empty or None
        """
        if not title or not title.strip():
            raise ValueError("Title must not be empty or None")
        
        new_id = self._get_next_id()
        new_todo = Todo(id=new_id, title=title.strip())
        self._todos.append(new_todo)
        return new_todo
    
    def get_todo(self, todo_id: int) -> Todo:
        """
        Retrieves a todo by its ID.
        
        Args:
            todo_id (int): The unique identifier of the todo
            
        Returns:
            Todo: Todo object
            
        Raises:
            ValueError: If todo with given ID doesn't exist
        """
        for todo in self._todos:
            if todo.id == todo_id:
                return todo
        raise ValueError(f"Todo with ID {todo_id} does not exist")
    
    def get_all_todos(self) -> List[Todo]:
        """
        Retrieves all todos.
        
        Returns:
            List[Todo]: List of Todo objects
        """
        return self._todos.copy()
    
    def update_todo(self, todo_id: int, title: str = None) -> Todo:
        """
        Updates properties of an existing todo.
        
        Args:
            todo_id (int): The unique identifier of the todo
            title (str, optional): New title for the todo
            
        Returns:
            Todo: Updated Todo object
            
        Raises:
            ValueError: If todo with given ID doesn't exist or if title is empty
        """
        todo_index = self._find_todo_index(todo_id)
        todo = self._todos[todo_index]
        
        if title is not None:
            if not title or not title.strip():
                raise ValueError("Title must not be empty")
            todo.update_title(title)
        
        return todo
    
    def delete_todo(self, todo_id: int) -> bool:
        """
        Removes a todo by its ID.
        
        Args:
            todo_id (int): The unique identifier of the todo
            
        Returns:
            bool: True if todo was deleted, False otherwise
            
        Raises:
            ValueError: If todo with given ID doesn't exist
        """
        todo_index = self._find_todo_index(todo_id)
        self._todos.pop(todo_index)
        return True
    
    def mark_complete(self, todo_id: int) -> Todo:
        """
        Marks a todo as complete.
        
        Args:
            todo_id (int): The unique identifier of the todo
            
        Returns:
            Todo: Updated Todo object
            
        Raises:
            ValueError: If todo with given ID doesn't exist
        """
        todo_index = self._find_todo_index(todo_id)
        todo = self._todos[todo_index]
        todo.completed = True
        return todo
    
    def mark_incomplete(self, todo_id: int) -> Todo:
        """
        Marks a todo as incomplete.
        
        Args:
            todo_id (int): The unique identifier of the todo
            
        Returns:
            Todo: Updated Todo object
            
        Raises:
            ValueError: If todo with given ID doesn't exist
        """
        todo_index = self._find_todo_index(todo_id)
        todo = self._todos[todo_index]
        todo.completed = False
        return todo