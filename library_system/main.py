"""
Main entry point for the Library Management System CLI.
Provides a user-friendly command-line interface.
"""

from storage import Storage
from services import LibraryService
from models import Book, Member
from typing import List, Optional


class LibraryCLI:
    """
    Command-line interface for the Library Management System.
    """
    
    def __init__(self) -> None:
        """Initialize the CLI and load data."""
        self.storage = Storage("database.json")
        self.service = None
        self._initialize_service()
    
    def _initialize_service(self) -> None:
        """Load data and initialize the service."""
        books_list, members_list, books_dict, members_dict, borrow_queues, history_stack = self.storage.load_data()
        self.service = LibraryService(
            books_list, members_list, books_dict, members_dict, borrow_queues, history_stack
        )
    
    def _save_data(self) -> None:
        """Save all data to the database."""
        self.storage.save_data(
            self.service.books_list,
            self.service.members_list,
            self.service.books_dict,
            self.service.members_dict,
            self.service.borrow_queues,
            self.service.history_stack
        )
    
    def _display_menu(self) -> None:
        """Display the main menu options."""
        print("\n" + "=" * 50)
        print("    LIBRARY MANAGEMENT SYSTEM")
        print("=" * 50)
        print("1.  Add Book")
        print("2.  Remove Book")
        print("3.  List All Books")
        print("4.  Search Book by Title")
        print("5.  Register Member")
        print("6.  List Members")
        print("7.  Borrow Book")
        print("8.  Return Book")
        print("9.  Show Borrow History")
        print("10. Exit")
        print("=" * 50)
    
    def _get_input(self, prompt: str) -> str:
        """
        Get user input with a prompt.
        
        Args:
            prompt: The prompt message.
            
        Returns:
            User input string.
        """
        return input(prompt).strip()
    
    def _get_int_input(self, prompt: str) -> Optional[int]:
        """
        Get integer input from user.
        
        Args:
            prompt: The prompt message.
            
        Returns:
            Integer value or None if invalid.
        """
        try:
            return int(self._get_input(prompt))
        except ValueError:
            return None
    
    def _add_book(self) -> None:
        """Handle adding a new book."""
        print("\n--- Add Book ---")
        title = self._get_input("Enter book title: ")
        if not title:
            print("Error: Title cannot be empty.")
            return
        
        author = self._get_input("Enter author name: ")
        if not author:
            print("Error: Author cannot be empty.")
            return
        
        year = self._get_int_input("Enter publication year: ")
        if year is None:
            print("Error: Invalid year.")
            return
        
        book = self.service.add_book(title, author, year)
        self._save_data()
        print(f"\n✓ Book added successfully!")
        print(f"  {book}")
    
    def _remove_book(self) -> None:
        """Handle removing a book."""
        print("\n--- Remove Book ---")
        book_id = self._get_int_input("Enter book ID to remove: ")
        if book_id is None:
            print("Error: Invalid book ID.")
            return
        
        success = self.service.remove_book(book_id)
        if success:
            self._save_data()
            print(f"\n✓ Book (ID: {book_id}) removed successfully!")
        else:
            print(f"\n✗ Error: Book not found or currently borrowed.")
    
    def _list_all_books(self) -> None:
        """Handle listing all books."""
        print("\n--- All Books ---")
        books = self.service.list_all_books()
        
        if not books:
            print("No books in the library.")
            return
        
        print(f"\nTotal books: {len(books)}\n")
        for book in books:
            print(f"  {book}")
    
    def _search_book_by_title(self) -> None:
        """Handle searching for a book by title."""
        print("\n--- Search Book by Title ---")
        title = self._get_input("Enter book title (or part of it): ")
        if not title:
            print("Error: Title cannot be empty.")
            return
        
        book = self.service.search_book_by_title(title)
        if book:
            print(f"\n✓ Book found:")
            print(f"  {book}")
        else:
            print(f"\n✗ No book found with title containing '{title}'.")
    
    def _register_member(self) -> None:
        """Handle registering a new member."""
        print("\n--- Register Member ---")
        name = self._get_input("Enter member name: ")
        if not name:
            print("Error: Name cannot be empty.")
            return
        
        member = self.service.register_member(name)
        self._save_data()
        print(f"\n✓ Member registered successfully!")
        print(f"  {member}")
    
    def _list_members(self) -> None:
        """Handle listing all members."""
        print("\n--- All Members ---")
        members = self.service.list_members()
        
        if not members:
            print("No members registered.")
            return
        
        print(f"\nTotal members: {len(members)}\n")
        for member in members:
            print(f"  {member}")
            if member.borrowed_books:
                print(f"    Currently borrowing: {', '.join(map(str, member.borrowed_books))}")
    
    def _borrow_book(self) -> None:
        """Handle borrowing a book."""
        print("\n--- Borrow Book ---")
        book_id = self._get_int_input("Enter book ID: ")
        if book_id is None:
            print("Error: Invalid book ID.")
            return
        
        member_id = self._get_int_input("Enter member ID: ")
        if member_id is None:
            print("Error: Invalid member ID.")
            return
        
        success, message = self.service.borrow_book(book_id, member_id)
        self._save_data()
        
        if success:
            print(f"\n✓ {message}")
        else:
            print(f"\n✗ {message}")
    
    def _return_book(self) -> None:
        """Handle returning a book."""
        print("\n--- Return Book ---")
        book_id = self._get_int_input("Enter book ID: ")
        if book_id is None:
            print("Error: Invalid book ID.")
            return
        
        member_id = self._get_int_input("Enter member ID: ")
        if member_id is None:
            print("Error: Invalid member ID.")
            return
        
        success, message = self.service.return_book(book_id, member_id)
        self._save_data()
        
        if success:
            print(f"\n✓ {message}")
        else:
            print(f"\n✗ {message}")
    
    def _show_borrow_history(self) -> None:
        """Handle showing borrow history."""
        print("\n--- Borrow/Return History (Most Recent First) ---")
        limit = self._get_int_input("Enter number of records to show (default 10): ")
        if limit is None or limit <= 0:
            limit = 10
        
        history = self.service.show_borrow_history(limit)
        
        if not history:
            print("No history available.")
            return
        
        print(f"\nShowing {len(history)} most recent records:\n")
        for i, record in enumerate(history, 1):
            action = record['action'].upper()
            auto_note = " (Auto-queued)" if record.get('auto_queued') else ""
            print(f"  {i}. [{action}]{auto_note}")
            print(f"     Book: {record['book_title']} (ID: {record['book_id']})")
            print(f"     Member: {record['member_name']} (ID: {record['member_id']})")
            print()
    
    def run(self) -> None:
        """Run the main CLI loop."""
        print("\nWelcome to the Library Management System!")
        
        while True:
            self._display_menu()
            choice = self._get_input("\nEnter your choice (1-10): ")
            
            if choice == "1":
                self._add_book()
            elif choice == "2":
                self._remove_book()
            elif choice == "3":
                self._list_all_books()
            elif choice == "4":
                self._search_book_by_title()
            elif choice == "5":
                self._register_member()
            elif choice == "6":
                self._list_members()
            elif choice == "7":
                self._borrow_book()
            elif choice == "8":
                self._return_book()
            elif choice == "9":
                self._show_borrow_history()
            elif choice == "10":
                print("\nThank you for using the Library Management System!")
                print("Goodbye!")
                break
            else:
                print("\n✗ Invalid choice. Please enter a number between 1 and 10.")
            
            # Pause before showing menu again
            input("\nPress Enter to continue...")


def main() -> None:
    """Main entry point."""
    cli = LibraryCLI()
    cli.run()


if __name__ == "__main__":
    main()

