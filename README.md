# Library Management System

A complete CLI-based Library Management System implemented in Python with explicit use of data structures.

## Project Structure

```
library_system/
├── __init__.py
├── main.py              # CLI interface and entry point
├── models.py            # Book and Member data models
├── storage.py           # JSON persistence layer
├── data_structures.py   # Custom Queue and Stack implementations
├── services.py          # Business logic layer
└── database.json        # JSON database (created automatically)
```

## Data Structures Used

1. **Array (Python list)**: Used to store all books and members
2. **Dictionary**: Maps `book_id -> Book` and `member_id -> Member`
3. **Queue**: Manages waiting list when books are unavailable (FIFO)
4. **Stack**: Maintains borrow/return history (LIFO - most recent first)

## Features

- Add/Remove Books
- List All Books
- Search Books by Title (linear search)
- Register Members
- List All Members
- Borrow Books
- Return Books
- Show Borrow/Return History
- Automatic queue management for unavailable books

## How to Run

```bash
cd library_system
python main.py
```

## Usage

1. Run the program using `python main.py`
2. Follow the menu prompts to perform operations
3. All data is automatically saved to `database.json`
4. Data persists between program runs

## Example Workflow

1. Add some books (Option 1)
2. Register members (Option 5)
3. Borrow books (Option 7)
4. View history (Option 9)
5. Return books (Option 8)

## Technical Details

- **OOP Design**: All components use classes and objects
- **Type Hints**: Full type annotations throughout
- **Error Handling**: Safe input validation and error messages
- **Persistence**: All data saved to JSON automatically
- **Modular Architecture**: Clean separation of concerns


