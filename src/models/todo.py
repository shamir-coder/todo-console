from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Todo:
    """
    Represents a single todo item with id, title, completion status, and creation timestamp.
    """
    id: int
    title: str
    completed: bool = False
    created_at: datetime = None

    def __post_init__(self):
        """
        Validates the todo after initialization.
        """
        if self.created_at is None:
            self.created_at = datetime.now()
        
        if not self.title or not self.title.strip():
            raise ValueError("Title must not be empty or None")
        
        if not isinstance(self.id, int) or self.id <= 0:
            raise ValueError("ID must be a positive integer")
    
    def update_title(self, new_title: str) -> None:
        """
        Updates the title of the todo with validation.
        """
        if not new_title or not new_title.strip():
            raise ValueError("Title must not be empty or None")
        self.title = new_title.strip()
    
    def toggle_completion(self) -> None:
        """
        Toggles the completion status of the todo.
        """
        self.completed = not self.completed