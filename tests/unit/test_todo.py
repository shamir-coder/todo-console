import pytest
from datetime import datetime
from src.models.todo import Todo


class TestTodo:
    """
    Unit tests for the Todo model.
    """
    
    def test_create_todo_with_valid_data(self):
        """Test creating a todo with valid data."""
        todo = Todo(id=1, title="Test todo")
        
        assert todo.id == 1
        assert todo.title == "Test todo"
        assert todo.completed is False
        assert isinstance(todo.created_at, datetime)
    
    def test_create_todo_with_completion_status(self):
        """Test creating a todo with completion status."""
        todo = Todo(id=1, title="Test todo", completed=True)
        
        assert todo.id == 1
        assert todo.title == "Test todo"
        assert todo.completed is True
    
    def test_create_todo_with_empty_title_raises_error(self):
        """Test that creating a todo with empty title raises ValueError."""
        with pytest.raises(ValueError, match="Title must not be empty or None"):
            Todo(id=1, title="")
    
    def test_create_todo_with_none_title_raises_error(self):
        """Test that creating a todo with None title raises ValueError."""
        with pytest.raises(ValueError, match="Title must not be empty or None"):
            Todo(id=1, title=None)
    
    def test_create_todo_with_whitespace_title_raises_error(self):
        """Test that creating a todo with whitespace-only title raises ValueError."""
        with pytest.raises(ValueError, match="Title must not be empty or None"):
            Todo(id=1, title="   ")
    
    def test_create_todo_with_invalid_id_raises_error(self):
        """Test that creating a todo with invalid ID raises ValueError."""
        with pytest.raises(ValueError, match="ID must be a positive integer"):
            Todo(id=0, title="Test todo")
        
        with pytest.raises(ValueError, match="ID must be a positive integer"):
            Todo(id=-1, title="Test todo")
    
    def test_update_title_with_valid_data(self):
        """Test updating the title of a todo."""
        todo = Todo(id=1, title="Original title")
        
        todo.update_title("New title")
        
        assert todo.title == "New title"
    
    def test_update_title_with_empty_title_raises_error(self):
        """Test that updating a todo with empty title raises ValueError."""
        todo = Todo(id=1, title="Original title")
        
        with pytest.raises(ValueError, match="Title must not be empty or None"):
            todo.update_title("")
    
    def test_update_title_with_none_title_raises_error(self):
        """Test that updating a todo with None title raises ValueError."""
        todo = Todo(id=1, title="Original title")
        
        with pytest.raises(ValueError, match="Title must not be empty or None"):
            todo.update_title(None)
    
    def test_update_title_with_whitespace_title_raises_error(self):
        """Test that updating a todo with whitespace-only title raises ValueError."""
        todo = Todo(id=1, title="Original title")
        
        with pytest.raises(ValueError, match="Title must not be empty or None"):
            todo.update_title("   ")
    
    def test_toggle_completion(self):
        """Test toggling the completion status of a todo."""
        todo = Todo(id=1, title="Test todo", completed=False)
        
        # Toggle from False to True
        todo.toggle_completion()
        assert todo.completed is True
        
        # Toggle from True to False
        todo.toggle_completion()
        assert todo.completed is False