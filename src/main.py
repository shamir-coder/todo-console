#!/usr/bin/env python3
"""
Main entry point for the Todo Console Application.
"""

import sys
import os

# Add the project root directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from services.todo_service import TodoService
from cli.todo_cli import TodoCLI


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