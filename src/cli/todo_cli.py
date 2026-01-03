import argparse
import sys
from typing import List, Optional
from ..services.todo_service import TodoService


class TodoCLI:
    """
    Handles command-line parsing, user interaction, and output formatting.
    """
    
    def __init__(self, service: TodoService):
        """
        Initializes the CLI with a TodoService instance.
        """
        self.service = service
        self.parser = self._create_parser()
    
    def _create_parser(self) -> argparse.ArgumentParser:
        """
        Creates and configures the argument parser.
        """
        parser = argparse.ArgumentParser(
            description="Todo Console Application",
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Examples:
  %(prog)s add "Buy groceries"
  %(prog)s list
  %(prog)s update 1 "Buy groceries and cook dinner"
  %(prog)s delete 1
  %(prog)s complete 1
  %(prog)s incomplete 1
            """.strip()
        )
        
        subparsers = parser.add_subparsers(dest='command', help='Available commands')
        
        # Add command
        add_parser = subparsers.add_parser('add', help='Add a new todo')
        add_parser.add_argument('title', nargs='+', help='The todo description')
        
        # List command
        subparsers.add_parser('list', help='List all todos')
        
        # Update command
        update_parser = subparsers.add_parser('update', help='Update a todo')
        update_parser.add_argument('id', type=int, help='The todo ID')
        update_parser.add_argument('title', nargs='+', help='The new todo description')
        
        # Delete command
        delete_parser = subparsers.add_parser('delete', help='Delete a todo')
        delete_parser.add_argument('id', type=int, help='The todo ID')
        
        # Complete command
        complete_parser = subparsers.add_parser('complete', help='Mark a todo as complete')
        complete_parser.add_argument('id', type=int, help='The todo ID')
        
        # Incomplete command
        incomplete_parser = subparsers.add_parser('incomplete', help='Mark a todo as incomplete')
        incomplete_parser.add_argument('id', type=int, help='The todo ID')
        
        return parser
    
    def run(self, args: Optional[List[str]] = None) -> int:
        """
        Runs the CLI with the given arguments.
        
        Args:
            args: List of command-line arguments (defaults to sys.argv)
            
        Returns:
            int: Exit code (0 for success, non-zero for errors)
        """
        if args is None:
            args = sys.argv[1:]
        
        if not args:
            # If no arguments provided, run in interactive mode
            return self._run_interactive()
        
        try:
            parsed_args = self.parser.parse_args(args)
            return self._execute_command(parsed_args)
        except SystemExit:
            # argparse calls sys.exit on error, so we catch it and return 1
            return 1
    
    def _execute_command(self, args) -> int:
        """
        Executes the command based on parsed arguments.
        """
        if args.command == 'add':
            title = ' '.join(args.title)
            return self._handle_add(title)
        elif args.command == 'list':
            return self._handle_list()
        elif args.command == 'update':
            title = ' '.join(args.title)
            return self._handle_update(args.id, title)
        elif args.command == 'delete':
            return self._handle_delete(args.id)
        elif args.command == 'complete':
            return self._handle_complete(args.id)
        elif args.command == 'incomplete':
            return self._handle_incomplete(args.id)
        else:
            print("Unknown command. Use --help for usage information.")
            return 1
    
    def _handle_add(self, title: str) -> int:
        """
        Handles the add command.
        """
        try:
            todo = self.service.add_todo(title)
            print(f"Added todo: {todo.title} (ID: {todo.id})")
            return 0
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1
    
    def _handle_list(self) -> int:
        """
        Handles the list command.
        """
        todos = self.service.get_all_todos()
        if not todos:
            print("No todos found.")
            return 0
        
        for todo in todos:
            status = "[x]" if todo.completed else "[ ]"
            print(f"{todo.id}. {status} {todo.title}")
        return 0
    
    def _handle_update(self, todo_id: int, title: str) -> int:
        """
        Handles the update command.
        """
        try:
            todo = self.service.update_todo(todo_id, title)
            print(f"Updated todo {todo.id}: {todo.title}")
            return 0
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1
    
    def _handle_delete(self, todo_id: int) -> int:
        """
        Handles the delete command.
        """
        try:
            self.service.delete_todo(todo_id)
            print(f"Deleted todo with ID: {todo_id}")
            return 0
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1
    
    def _handle_complete(self, todo_id: int) -> int:
        """
        Handles the complete command.
        """
        try:
            todo = self.service.mark_complete(todo_id)
            print(f"Todo {todo.id} marked as complete")
            return 0
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1
    
    def _handle_incomplete(self, todo_id: int) -> int:
        """
        Handles the incomplete command.
        """
        try:
            todo = self.service.mark_incomplete(todo_id)
            print(f"Todo {todo.id} marked as incomplete")
            return 0
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1
    
    def _run_interactive(self) -> int:
        """
        Runs the CLI in interactive mode.
        """
        print("Todo Console Application")
        print("Type 'help' for available commands, 'quit' or 'exit' to exit")
        
        while True:
            try:
                user_input = input("> ").strip()
                
                if not user_input:
                    continue
                
                if user_input.lower() in ['quit', 'exit']:
                    print("Goodbye!")
                    return 0
                
                if user_input.lower() == 'help':
                    self.parser.print_help()
                    continue
                
                # Split the input into arguments
                args = user_input.split()
                parsed_args = self.parser.parse_args(args)
                result = self._execute_command(parsed_args)
                
                # Continue in interactive mode regardless of command result
                continue
                
            except ValueError:
                # This happens when the parser can't parse the input
                print("Invalid command. Type 'help' for available commands.")
            except KeyboardInterrupt:
                print("\nGoodbye!")
                return 0
            except SystemExit:
                # argparse calls sys.exit on error, so we catch it and continue
                continue