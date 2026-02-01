"""
Storage module for persisting library data to JSON files.
Handles loading and saving of all library data.
"""

import json
import os
from typing import Dict, List, Tuple
from models import Book, Member
from data_structures import Queue, Stack


class Storage:
    """
    Handles persistence of library data to JSON files.
    """
    
    def __init__(self, db_file: str = "database.json") -> None:
        """
        Initialize the storage with a database file path.
        
        Args:
            db_file: Path to the JSON database file.
        """
        self.db_file = db_file
    
    def load_data(self) -> Tuple[List[Book], List[Member], Dict[int, Book], Dict[int, Member], Dict[int, Queue], Stack]:
        """
        Load all data from the JSON database file.
        
        Returns:
            Tuple containing:
            - books_list: List of all books
            - members_list: List of all members
            - books_dict: Dictionary mapping book_id -> Book
            - members_dict: Dictionary mapping member_id -> Member
            - borrow_queues: Dictionary mapping book_id -> Queue of waiting members
            - history_stack: Stack containing borrow/return history
        """
        # Initialize default data structures
        books_list: List[Book] = []
        members_list: List[Member] = []
        books_dict: Dict[int, Book] = {}
        members_dict: Dict[int, Member] = {}
        borrow_queues: Dict[int, Queue] = {}
        history_stack = Stack()
        
        # If database file doesn't exist, return empty structures
        if not os.path.exists(self.db_file):
            return books_list, members_list, books_dict, members_dict, borrow_queues, history_stack
        
        try:
            with open(self.db_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Load books
            if 'books' in data:
                for book_data in data['books']:
                    book = Book.from_dict(book_data)
                    books_list.append(book)
                    books_dict[book.id] = book
            
            # Load members
            if 'members' in data:
                for member_data in data['members']:
                    member = Member.from_dict(member_data)
                    members_list.append(member)
                    members_dict[member.id] = member
            
            # Load borrow queues
            if 'borrow_queues' in data:
                for book_id_str, queue_data in data['borrow_queues'].items():
                    book_id = int(book_id_str)
                    queue = Queue()
                    for member_id in queue_data:
                        queue.enqueue(member_id)
                    borrow_queues[book_id] = queue
            
            # Load history stack
            if 'history' in data:
                for history_item in reversed(data['history']):  # Reverse to maintain LIFO order
                    history_stack.push(history_item)
        
        except (json.JSONDecodeError, KeyError, ValueError) as e:
            print(f"Error loading data: {e}")
            print("Starting with empty database.")
        
        return books_list, members_list, books_dict, members_dict, borrow_queues, history_stack
    
    def save_data(self, books_list: List[Book], members_list: List[Member], 
                  books_dict: Dict[int, Book], members_dict: Dict[int, Member],
                  borrow_queues: Dict[int, Queue], history_stack: Stack) -> None:
        """
        Save all data to the JSON database file.
        
        Args:
            books_list: List of all books.
            members_list: List of all members.
            books_dict: Dictionary mapping book_id -> Book.
            members_dict: Dictionary mapping member_id -> Member.
            borrow_queues: Dictionary mapping book_id -> Queue of waiting members.
            history_stack: Stack containing borrow/return history.
        """
        # Convert books to dictionaries
        books_data = [book.to_dict() for book in books_list]
        
        # Convert members to dictionaries
        members_data = [member.to_dict() for member in members_list]
        
        # Convert borrow queues to dictionaries
        queues_data = {}
        for book_id, queue in borrow_queues.items():
            queue_list = []
            # Create a temporary queue to preserve order
            temp_queue = Queue()
            while not queue.is_empty():
                item = queue.dequeue()
                queue_list.append(item)
                temp_queue.enqueue(item)
            # Restore the original queue
            while not temp_queue.is_empty():
                queue.enqueue(temp_queue.dequeue())
            queues_data[str(book_id)] = queue_list
        
        # Convert history stack to list (reversed to maintain order when loading)
        history_data = []
        temp_stack = Stack()
        while not history_stack.is_empty():
            item = history_stack.pop()
            history_data.append(item)
            temp_stack.push(item)
        # Restore the original stack
        while not temp_stack.is_empty():
            history_stack.push(temp_stack.pop())
        # Reverse to maintain LIFO order in JSON
        history_data.reverse()
        
        # Create the complete data structure
        data = {
            'books': books_data,
            'members': members_data,
            'borrow_queues': queues_data,
            'history': history_data
        }
        
        # Write to file
        try:
            with open(self.db_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except IOError as e:
            print(f"Error saving data: {e}")

