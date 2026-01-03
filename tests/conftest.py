"""
Test configuration and fixtures for pytest.
"""
import pytest
from src.services.todo_service import TodoService


@pytest.fixture
def todo_service():
    """
    Fixture that provides a fresh TodoService instance for each test.
    """
    return TodoService()