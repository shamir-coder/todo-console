import pytest
import sys
from io import StringIO
from unittest.mock import patch
from src.services.todo_service import TodoService
from src.cli.todo_cli import TodoCLI


class TestCLiIntegration:
    """
    Integration tests for CLI commands.
    """
    
    def test_add_and_list_todos(self):
        """Test adding todos and then listing them."""
        service = TodoService()
        cli = TodoCLI(service)
        
        # Add a todo
        exit_code = cli._handle_add("Buy groceries")
        assert exit_code == 0
        assert len(service.get_all_todos()) == 1
        
        # List todos
        with patch('sys.stdout', new=StringIO()) as fake_out:
            exit_code = cli._handle_list()
            output = fake_out.getvalue()
            
            assert exit_code == 0
            assert "Buy groceries" in output
            assert "[ ]" in output  # Incomplete status
    
    def test_add_multiple_and_list_todos(self):
        """Test adding multiple todos and then listing them."""
        service = TodoService()
        cli = TodoCLI(service)
        
        # Add multiple todos
        cli._handle_add("Buy groceries")
        cli._handle_add("Walk the dog")
        
        # List todos
        with patch('sys.stdout', new=StringIO()) as fake_out:
            cli._handle_list()
            output = fake_out.getvalue()
            
            assert "Buy groceries" in output
            assert "Walk the dog" in output
            assert output.count("[ ]") == 2  # Both incomplete
    
    def test_add_update_and_list_todos(self):
        """Test adding, updating, and listing a todo."""
        service = TodoService()
        cli = TodoCLI(service)
        
        # Add a todo
        add_result = cli._handle_add("Original task")
        assert add_result == 0
        
        todos = service.get_all_todos()
        assert len(todos) == 1
        original_todo = todos[0]
        
        # Update the todo
        update_result = cli._handle_update(original_todo.id, "Updated task")
        assert update_result == 0
        
        # List todos to verify update
        with patch('sys.stdout', new=StringIO()) as fake_out:
            cli._handle_list()
            output = fake_out.getvalue()
            
            assert "Updated task" in output
            assert "Original task" not in output
    
    def test_add_complete_and_list_todos(self):
        """Test adding, completing, and listing a todo."""
        service = TodoService()
        cli = TodoCLI(service)
        
        # Add a todo
        cli._handle_add("Incomplete task")
        todos = service.get_all_todos()
        assert len(todos) == 1
        todo = todos[0]
        assert todo.completed is False
        
        # Complete the todo
        complete_result = cli._handle_complete(todo.id)
        assert complete_result == 0
        
        # List todos to verify completion
        with patch('sys.stdout', new=StringIO()) as fake_out:
            cli._handle_list()
            output = fake_out.getvalue()
            
            assert "[x]" in output  # Completed status
    
    def test_add_delete_and_list_todos(self):
        """Test adding, deleting, and listing todos."""
        service = TodoService()
        cli = TodoCLI(service)
        
        # Add a todo
        cli._handle_add("Task to delete")
        todos_before = service.get_all_todos()
        assert len(todos_before) == 1
        todo = todos_before[0]
        
        # Delete the todo
        delete_result = cli._handle_delete(todo.id)
        assert delete_result == 0
        
        # List todos to verify deletion
        with patch('sys.stdout', new=StringIO()) as fake_out:
            cli._handle_list()
            output = fake_out.getvalue()
            
            assert "Task to delete" not in output
            assert "No todos found." in output
    
    def test_command_line_interface_add_and_list(self):
        """Test the command line interface for add and list commands."""
        service = TodoService()
        cli = TodoCLI(service)
        
        # Test add command
        with patch.object(sys, 'argv', ['main.py', 'add', 'Command', 'line', 'task']):
            exit_code = cli.run(['add', 'Command', 'line', 'task'])
            assert exit_code == 0
        
        # Test list command
        with patch('sys.stdout', new=StringIO()) as fake_out:
            exit_code = cli.run(['list'])
            output = fake_out.getvalue()
            
            assert exit_code == 0
            assert "Command line task" in output
    
    def test_error_handling_for_invalid_todo_id(self):
        """Test error handling when using invalid todo ID."""
        service = TodoService()
        cli = TodoCLI(service)
        
        # Try to update a non-existent todo
        with patch('sys.stderr', new=StringIO()) as fake_err:
            exit_code = cli._handle_update(999, "New title")
            error_output = fake_err.getvalue()
            
            assert exit_code == 1
            assert "Error:" in error_output
            assert "does not exist" in error_output