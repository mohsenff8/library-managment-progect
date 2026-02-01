"""
Services layer for the Library Management System.
Contains business logic for all library operations.
"""

from typing import List, Dict, Optional, Tuple
from models import Book, Member
from data_structures import Queue, Stack


class LibraryService:
    """
    Service class containing all business logic for library operations.
    """
    
    def __init__(self, books_list: List[Book], members_list: List[Member],
                 books_dict: Dict[int, Book], members_dict: Dict[int, Member],
                 borrow_queues: Dict[int, Queue], history_stack: Stack) -> None:
        """
        Initialize the library service with data structures.
        
        Args:
            books_list: List of all books (Array).
            members_list: List of all members (Array).
            books_dict: Dictionary mapping book_id -> Book.
            members_dict: Dictionary mapping member_id -> Member.
            borrow_queues: Dictionary mapping book_id -> Queue of waiting members.
            history_stack: Stack for maintaining borrow/return history.
        """
        self.books_list = books_list
        self.members_list = members_list
        self.books_dict = books_dict
        self.members_dict = members_dict
        self.borrow_queues = borrow_queues
        self.history_stack = history_stack
        self.next_book_id = self._get_next_id(books_list)
        self.next_member_id = self._get_next_id(members_list)
    
    @staticmethod
    def _get_next_id(items: List) -> int:
        """
        Get the next available ID for books or members.
        
        Args:
            items: List of books or members.
            
        Returns:
            Next available ID.
        """
        if not items:
            return 1
        max_id = max(item.id for item in items)
        return max_id + 1
    
    def add_book(self, title: str, author: str, year: int) -> Book:
        """
        Add a new book to the library.
        
        Args:
            title: Title of the book.
            author: Author of the book.
            year: Publication year.
            
        Returns:
            The newly created Book instance.
        """
        book = Book(self.next_book_id, title, author, year, available=True)
        self.books_list.append(book)  # Add to array
        self.books_dict[book.id] = book  # Add to dictionary
        self.next_book_id += 1
        return book
    
    def remove_book(self, book_id: int) -> bool:
        """
        Remove a book from the library.
        
        Args:
            book_id: ID of the book to remove.
            
        Returns:
            True if book was removed, False if not found or currently borrowed.
        """
        if book_id not in self.books_dict:
            return False
        
        book = self.books_dict[book_id]
        
        # Check if book is currently borrowed
        if not book.available:
            return False
        
        # Remove from dictionary
        del self.books_dict[book_id]
        
        # Remove from array (list)
        self.books_list = [b for b in self.books_list if b.id != book_id]
        
        # Remove any associated queue
        if book_id in self.borrow_queues:
            del self.borrow_queues[book_id]
        
        return True
    
    def list_all_books(self) -> List[Book]:
        """
        Get a list of all books.
        
        Returns:
            List of all books.
        """
        return self.books_list.copy()
    
    def search_book_by_title(self, title: str) -> Optional[Book]:
        """
        Search for a book by title using linear search.
        
        Args:
            title: Title to search for (case-insensitive partial match).
            
        Returns:
            First matching Book, or None if not found.
        """
        title_lower = title.lower()
        # Linear search through the books array
        for book in self.books_list:
            if title_lower in book.title.lower():
                return book
        return None
    
    def register_member(self, name: str) -> Member:
        """
        Register a new member.
        
        Args:
            name: Name of the member.
            
        Returns:
            The newly created Member instance.
        """
        member = Member(self.next_member_id, name, [])
        self.members_list.append(member)  # Add to array
        self.members_dict[member.id] = member  # Add to dictionary
        self.next_member_id += 1
        return member
    
    def list_members(self) -> List[Member]:
        """
        Get a list of all members.
        
        Returns:
            List of all members.
        """
        return self.members_list.copy()
    
    def borrow_book(self, book_id: int, member_id: int) -> Tuple[bool, str]:
        """
        Borrow a book for a member.
        
        Args:
            book_id: ID of the book to borrow.
            member_id: ID of the member borrowing the book.
            
        Returns:
            Tuple of (success: bool, message: str).
        """
        # Check if book exists
        if book_id not in self.books_dict:
            return False, "Book not found."
        
        # Check if member exists
        if member_id not in self.members_dict:
            return False, "Member not found."
        
        book = self.books_dict[book_id]
        member = self.members_dict[member_id]
        
        # Check if book is available
        if book.available:
            book.available = False
            member.borrowed_books.append(book_id)
            
            # Add to history stack
            history_item = {
                'action': 'borrow',
                'book_id': book_id,
                'book_title': book.title,
                'member_id': member_id,
                'member_name': member.name
            }
            self.history_stack.push(history_item)
            
            return True, f"Book '{book.title}' borrowed successfully by {member.name}."
        else:
            # Book is not available, add to queue
            if book_id not in self.borrow_queues:
                self.borrow_queues[book_id] = Queue()
            
            # Check if member is already in queue
            temp_queue = Queue()
            already_in_queue = False
            while not self.borrow_queues[book_id].is_empty():
                queued_member_id = self.borrow_queues[book_id].dequeue()
                temp_queue.enqueue(queued_member_id)
                if queued_member_id == member_id:
                    already_in_queue = True
            
            # Restore queue
            while not temp_queue.is_empty():
                self.borrow_queues[book_id].enqueue(temp_queue.dequeue())
            
            if not already_in_queue:
                self.borrow_queues[book_id].enqueue(member_id)
                return False, f"Book '{book.title}' is currently borrowed. You have been added to the waiting queue."
            else:
                return False, f"Book '{book.title}' is currently borrowed. You are already in the waiting queue."
    
    def return_book(self, book_id: int, member_id: int) -> Tuple[bool, str]:
        """
        Return a borrowed book.
        
        Args:
            book_id: ID of the book to return.
            member_id: ID of the member returning the book.
            
        Returns:
            Tuple of (success: bool, message: str).
        """
        # Check if book exists
        if book_id not in self.books_dict:
            return False, "Book not found."
        
        # Check if member exists
        if member_id not in self.members_dict:
            return False, "Member not found."
        
        book = self.books_dict[book_id]
        member = self.members_dict[member_id]
        
        # Check if member has borrowed this book
        if book_id not in member.borrowed_books:
            return False, f"Member {member.name} has not borrowed this book."
        
        # Return the book
        book.available = True
        member.borrowed_books.remove(book_id)
        
        # Add to history stack
        history_item = {
            'action': 'return',
            'book_id': book_id,
            'book_title': book.title,
            'member_id': member_id,
            'member_name': member.name
        }
        self.history_stack.push(history_item)
        
        # Check if there's a waiting queue for this book
        message = f"Book '{book.title}' returned successfully by {member.name}."
        if book_id in self.borrow_queues and not self.borrow_queues[book_id].is_empty():
            next_member_id = self.borrow_queues[book_id].dequeue()
            if next_member_id in self.members_dict:
                next_member = self.members_dict[next_member_id]
                # Automatically assign to next person in queue
                book.available = False
                next_member.borrowed_books.append(book_id)
                
                # Add to history stack
                auto_borrow_item = {
                    'action': 'borrow',
                    'book_id': book_id,
                    'book_title': book.title,
                    'member_id': next_member_id,
                    'member_name': next_member.name,
                    'auto_queued': True
                }
                self.history_stack.push(auto_borrow_item)
                
                message += f" Automatically assigned to {next_member.name} from waiting queue."
        
        return True, message
    
    def show_borrow_history(self, limit: int = 10) -> List[dict]:
        """
        Show the borrow/return history from the stack.
        
        Args:
            limit: Maximum number of history items to show.
            
        Returns:
            List of history items (most recent first).
        """
        history_items = []
        temp_stack = Stack()
        
        # Pop items from stack to get history (LIFO - most recent first)
        count = 0
        while not self.history_stack.is_empty() and count < limit:
            item = self.history_stack.pop()
            history_items.append(item)
            temp_stack.push(item)
            count += 1
        
        # Restore the stack
        while not temp_stack.is_empty():
            self.history_stack.push(temp_stack.pop())
        
        return history_items

