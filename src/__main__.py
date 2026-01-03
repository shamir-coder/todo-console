"""
Main entry point for the Todo Console Application when run as a module.
"""

from .services.todo_service import TodoService
from .cli.todo_cli import TodoCLI
import sys


def main():
    """
    Main function to run the Todo Console Application.
    """
    # Initialize the service and CLI
    service = TodoService()
    cli = TodoCLI(service)
    
    # Run the CLI with command-line arguments
    exit_code = cli.run()
    sys.exit(exit_code)


if __name__ == "__main__":
    main()