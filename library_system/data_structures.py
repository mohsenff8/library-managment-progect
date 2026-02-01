"""
Custom data structures implementation for the Library Management System.
This module contains Queue and Stack implementations using Python lists.
"""

from typing import Any, Optional


class Queue:
    """
    A custom Queue implementation using a Python list (array).
    Follows FIFO (First In First Out) principle.
    """
    
    def __init__(self) -> None:
        """Initialize an empty queue."""
        self._items: list[Any] = []
    
    def enqueue(self, item: Any) -> None:
        """
        Add an item to the rear of the queue.
        
        Args:
            item: The item to add to the queue.
        """
        self._items.append(item)
    
    def dequeue(self) -> Optional[Any]:
        """
        Remove and return the item from the front of the queue.
        
        Returns:
            The item from the front of the queue, or None if queue is empty.
        """
        if self.is_empty():
            return None
        return self._items.pop(0)
    
    def peek(self) -> Optional[Any]:
        """
        Return the item at the front of the queue without removing it.
        
        Returns:
            The item at the front of the queue, or None if queue is empty.
        """
        if self.is_empty():
            return None
        return self._items[0]
    
    def is_empty(self) -> bool:
        """
        Check if the queue is empty.
        
        Returns:
            True if queue is empty, False otherwise.
        """
        return len(self._items) == 0
    
    def size(self) -> int:
        """
        Get the number of items in the queue.
        
        Returns:
            The size of the queue.
        """
        return len(self._items)
    
    def __str__(self) -> str:
        """String representation of the queue."""
        return str(self._items)
    
    def __len__(self) -> int:
        """Return the size of the queue."""
        return len(self._items)


class Stack:
    """
    A custom Stack implementation using a Python list (array).
    Follows LIFO (Last In First Out) principle.
    """
    
    def __init__(self) -> None:
        """Initialize an empty stack."""
        self._items: list[Any] = []
    
    def push(self, item: Any) -> None:
        """
        Add an item to the top of the stack.
        
        Args:
            item: The item to push onto the stack.
        """
        self._items.append(item)
    
    def pop(self) -> Optional[Any]:
        """
        Remove and return the item from the top of the stack.
        
        Returns:
            The item from the top of the stack, or None if stack is empty.
        """
        if self.is_empty():
            return None
        return self._items.pop()
    
    def peek(self) -> Optional[Any]:
        """
        Return the item at the top of the stack without removing it.
        
        Returns:
            The item at the top of the stack, or None if stack is empty.
        """
        if self.is_empty():
            return None
        return self._items[-1]
    
    def is_empty(self) -> bool:
        """
        Check if the stack is empty.
        
        Returns:
            True if stack is empty, False otherwise.
        """
        return len(self._items) == 0
    
    def size(self) -> int:
        """
        Get the number of items in the stack.
        
        Returns:
            The size of the stack.
        """
        return len(self._items)
    
    def __str__(self) -> str:
        """String representation of the stack."""
        return str(self._items)
    
    def __len__(self) -> int:
        """Return the size of the stack."""
        return len(self._items)


