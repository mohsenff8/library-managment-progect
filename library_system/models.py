"""
Data models for the Library Management System.
Contains Book and Member classes.
"""

from typing import List


class Book:
    """
    Represents a book in the library system.
    """
    
    def __init__(self, book_id: int, title: str, author: str, year: int, available: bool = True) -> None:
        """
        Initialize a Book instance.
        
        Args:
            book_id: Unique identifier for the book.
            title: Title of the book.
            author: Author of the book.
            year: Publication year.
            available: Whether the book is available for borrowing (default: True).
        """
        self.id = book_id
        self.title = title
        self.author = author
        self.year = year
        self.available = available
    
    def to_dict(self) -> dict:
        """
        Convert the book to a dictionary for JSON serialization.
        
        Returns:
            Dictionary representation of the book.
        """
        return {
            'id': self.id,
            'title': self.title,
            'author': self.author,
            'year': self.year,
            'available': self.available
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Book':
        """
        Create a Book instance from a dictionary.
        
        Args:
            data: Dictionary containing book data.
            
        Returns:
            Book instance.
        """
        return cls(
            book_id=data['id'],
            title=data['title'],
            author=data['author'],
            year=data['year'],
            available=data.get('available', True)
        )
    
    def __str__(self) -> str:
        """String representation of the book."""
        status = "Available" if self.available else "Borrowed"
        return f"ID: {self.id} | {self.title} by {self.author} ({self.year}) - {status}"
    
    def __repr__(self) -> str:
        """Developer-friendly string representation."""
        return f"Book(id={self.id}, title='{self.title}', author='{self.author}', year={self.year}, available={self.available})"


class Member:
    """
    Represents a member in the library system.
    """
    
    def __init__(self, member_id: int, name: str, borrowed_books: List[int] = None) -> None:
        """
        Initialize a Member instance.
        
        Args:
            member_id: Unique identifier for the member.
            name: Name of the member.
            borrowed_books: List of book IDs currently borrowed (default: empty list).
        """
        self.id = member_id
        self.name = name
        self.borrowed_books = borrowed_books if borrowed_books is not None else []
    
    def to_dict(self) -> dict:
        """
        Convert the member to a dictionary for JSON serialization.
        
        Returns:
            Dictionary representation of the member.
        """
        return {
            'id': self.id,
            'name': self.name,
            'borrowed_books': self.borrowed_books
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Member':
        """
        Create a Member instance from a dictionary.
        
        Args:
            data: Dictionary containing member data.
            
        Returns:
            Member instance.
        """
        return cls(
            member_id=data['id'],
            name=data['name'],
            borrowed_books=data.get('borrowed_books', [])
        )
    
    def __str__(self) -> str:
        """String representation of the member."""
        return f"ID: {self.id} | {self.name} | Borrowed Books: {len(self.borrowed_books)}"
    
    def __repr__(self) -> str:
        """Developer-friendly string representation."""
        return f"Member(id={self.id}, name='{self.name}', borrowed_books={self.borrowed_books})"


