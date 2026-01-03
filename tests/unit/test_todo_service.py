import pytest
from src.services.todo_service import TodoService
from src.models.todo import Todo


class TestTodoService:
    """
    Unit tests for the TodoService.
    """
    
    def test_add_todo_with_valid_title(self):
        """Test adding a todo with a valid title."""
        service = TodoService()
        
        todo = service.add_todo("Test todo")
        
        assert todo.id == 1
        assert todo.title == "Test todo"
        assert todo.completed is False
        assert len(service.get_all_todos()) == 1
    
    def test_add_todo_with_empty_title_raises_error(self):
        """Test that adding a todo with empty title raises ValueError."""
        service = TodoService()
        
        with pytest.raises(ValueError, match="Title must not be empty or None"):
            service.add_todo("")
    
    def test_add_todo_with_none_title_raises_error(self):
        """Test that adding a todo with None title raises ValueError."""
        service = TodoService()
        
        with pytest.raises(ValueError, match="Title must not be empty or None"):
            service.add_todo(None)
    
    def test_add_todo_with_whitespace_title_raises_error(self):
        """Test that adding a todo with whitespace-only title raises ValueError."""
        service = TodoService()
        
        with pytest.raises(ValueError, match="Title must not be empty or None"):
            service.add_todo("   ")
    
    def test_get_todo_by_id(self):
        """Test retrieving a todo by its ID."""
        service = TodoService()
        added_todo = service.add_todo("Test todo")
        
        retrieved_todo = service.get_todo(added_todo.id)
        
        assert retrieved_todo.id == added_todo.id
        assert retrieved_todo.title == added_todo.title
        assert retrieved_todo.completed == added_todo.completed
    
    def test_get_todo_by_invalid_id_raises_error(self):
        """Test that retrieving a todo with invalid ID raises ValueError."""
        service = TodoService()
        
        with pytest.raises(ValueError, match="Todo with ID 999 does not exist"):
            service.get_todo(999)
    
    def test_get_all_todos_returns_empty_list_initially(self):
        """Test that get_all_todos returns an empty list initially."""
        service = TodoService()
        
        todos = service.get_all_todos()
        
        assert todos == []
        assert len(todos) == 0
    
    def test_get_all_todos_returns_all_added_todos(self):
        """Test that get_all_todos returns all added todos."""
        service = TodoService()
        todo1 = service.add_todo("First todo")
        todo2 = service.add_todo("Second todo")
        
        todos = service.get_all_todos()
        
        assert len(todos) == 2
        assert todo1 in todos
        assert todo2 in todos
    
    def test_get_all_todos_returns_copy_not_direct_reference(self):
        """Test that get_all_todos returns a copy, not a direct reference."""
        service = TodoService()
        original_todos = service.get_all_todos()
        
        # Add a todo
        service.add_todo("New todo")
        
        # The original list should not be affected
        new_todos = service.get_all_todos()
        
        assert len(original_todos) == 0
        assert len(new_todos) == 1
    
    def test_update_todo_title(self):
        """Test updating a todo's title."""
        service = TodoService()
        original_todo = service.add_todo("Original title")
        
        updated_todo = service.update_todo(original_todo.id, "Updated title")
        
        assert updated_todo.id == original_todo.id
        assert updated_todo.title == "Updated title"
        assert updated_todo.completed == original_todo.completed
    
    def test_update_todo_with_none_title_parameter_keeps_original_title(self):
        """Test that updating a todo with title=None keeps the original title."""
        service = TodoService()
        original_todo = service.add_todo("Original title")
        
        updated_todo = service.update_todo(original_todo.id, None)
        
        assert updated_todo.id == original_todo.id
        assert updated_todo.title == "Original title"
    
    def test_update_todo_with_empty_title_raises_error(self):
        """Test that updating a todo with empty title raises ValueError."""
        service = TodoService()
        original_todo = service.add_todo("Original title")
        
        with pytest.raises(ValueError, match="Title must not be empty"):
            service.update_todo(original_todo.id, "")
    
    def test_update_todo_with_whitespace_title_raises_error(self):
        """Test that updating a todo with whitespace-only title raises ValueError."""
        service = TodoService()
        original_todo = service.add_todo("Original title")
        
        with pytest.raises(ValueError, match="Title must not be empty"):
            service.update_todo(original_todo.id, "   ")
    
    def test_update_todo_with_invalid_id_raises_error(self):
        """Test that updating a todo with invalid ID raises ValueError."""
        service = TodoService()
        
        with pytest.raises(ValueError, match="Todo with ID 999 does not exist"):
            service.update_todo(999, "New title")
    
    def test_delete_todo_by_id(self):
        """Test deleting a todo by its ID."""
        service = TodoService()
        added_todo = service.add_todo("Test todo")
        
        result = service.delete_todo(added_todo.id)
        
        assert result is True
        assert len(service.get_all_todos()) == 0
    
    def test_delete_todo_with_invalid_id_raises_error(self):
        """Test that deleting a todo with invalid ID raises ValueError."""
        service = TodoService()
        
        with pytest.raises(ValueError, match="Todo with ID 999 does not exist"):
            service.delete_todo(999)
    
    def test_mark_complete(self):
        """Test marking a todo as complete."""
        service = TodoService()
        added_todo = service.add_todo("Test todo")
        assert added_todo.completed is False
        
        completed_todo = service.mark_complete(added_todo.id)
        
        assert completed_todo.id == added_todo.id
        assert completed_todo.completed is True
    
    def test_mark_incomplete(self):
        """Test marking a todo as incomplete."""
        service = TodoService()
        added_todo = service.add_todo("Test todo")
        completed_todo = service.mark_complete(added_todo.id)
        assert completed_todo.completed is True
        
        incomplete_todo = service.mark_incomplete(completed_todo.id)
        
        assert incomplete_todo.id == completed_todo.id
        assert incomplete_todo.completed is False
    
    def test_mark_complete_with_invalid_id_raises_error(self):
        """Test that marking a todo as complete with invalid ID raises ValueError."""
        service = TodoService()
        
        with pytest.raises(ValueError, match="Todo with ID 999 does not exist"):
            service.mark_complete(999)
    
    def test_mark_incomplete_with_invalid_id_raises_error(self):
        """Test that marking a todo as incomplete with invalid ID raises ValueError."""
        service = TodoService()
        
        with pytest.raises(ValueError, match="Todo with ID 999 does not exist"):
            service.mark_incomplete(999)
    
    def test_unique_id_generation(self):
        """Test that IDs are generated uniquely."""
        service = TodoService()
        
        todo1 = service.add_todo("First todo")
        todo2 = service.add_todo("Second todo")
        todo3 = service.add_todo("Third todo")
        
        assert todo1.id == 1
        assert todo2.id == 2
        assert todo3.id == 3
        assert len(set([todo1.id, todo2.id, todo3.id])) == 3  # All IDs are unique