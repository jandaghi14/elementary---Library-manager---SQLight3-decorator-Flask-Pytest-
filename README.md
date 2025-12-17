# Book Library API

A REST API for managing a library system with authors and books. Books can be borrowed and returned, with availability tracking.

## Features

- Manage authors and books with relational database (Foreign Keys)
- Borrow and return books with availability validation
- Custom decorator for availability checking
- JOIN queries to display books with author names
- Comprehensive pytest test suite

## Technology Stack

- **Flask** - Web framework
- **SQLite** - Database with foreign key relationships
- **pytest** - Testing framework

## Database Schema

### Authors Table
- `id` (INTEGER, Primary Key)
- `name` (TEXT, NOT NULL)

### Books Table
- `id` (INTEGER, Primary Key)
- `title` (TEXT, NOT NULL)
- `author_id` (INTEGER, Foreign Key → authors.id)
- `available` (INTEGER, Default: 1)

## API Endpoints

### Authors

**GET /lib/authors**
- Get all authors
- Response: `[{id: name}, ...]`

**POST /lib/authors/**
- Add new author
- Body: `{"name": "Author Name"}`
- Response: `{"message": "The author [name] added successfully!"}`
- Status: 201 (Created) or 404 (Already exists)

### Books

**GET /lib/books**
- Get all books with author names (JOIN query)
- Response: `[{"id": 1, "Book": "Title", "Author": "Name", "Available": true}, ...]`

**POST /lib/books/**
- Add new book (auto-creates author if doesn't exist)
- Body: `{"title": "Book Title", "author_name": "Author Name"}`
- Response: `{"message": "Book [title] added successfully!"}`
- Status: 201 (Created)

**POST /lib/books/<book_id>/borrow**
- Borrow a book (uses @check_available decorator)
- Response: `{"message": "the book is successfully borrowed"}`
- Status: 201 (Success), 401 (Unavailable), 404 (Not found)

**POST /lib/books/<book_id>/return_book**
- Return a borrowed book
- Response: `{"message": "The book is returned and set in database successfully!"}`
- Status: 201 (Success)

## Installation & Setup

1. Clone the repository:
```bash
git clone https://github.com/jandaghi14/book-library-api.git
cd book-library-api
```

2. Install dependencies:
```bash
pip install flask pytest
```

3. Run the application:
```bash
python app.py
```

The API will be available at `http://127.0.0.1:5000`

## Running Tests

Run all tests:
```bash
pytest test_library.py -v
```

Run specific test:
```bash
pytest test_library.py::test_add_author -v
```

## Example Usage

### Add an Author
```bash
curl -X POST http://127.0.0.1:5000/lib/authors/ \
  -H "Content-Type: application/json" \
  -d '{"name": "J.K. Rowling"}'
```

### Add a Book
```bash
curl -X POST http://127.0.0.1:5000/lib/books/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Harry Potter", "author_name": "J.K. Rowling"}'
```

### Get All Books
```bash
curl http://127.0.0.1:5000/lib/books
```

### Borrow a Book
```bash
curl -X POST http://127.0.0.1:5000/lib/books/1/borrow
```

### Return a Book
```bash
curl -X POST http://127.0.0.1:5000/lib/books/1/return_book
```

## Project Structure
```
book-library-api/
├── app.py              # Flask application and routes
├── database.py         # Database operations and decorator
├── test_library.py     # Pytest test suite
├── Library.db          # SQLite database (auto-created)
├── README.md           # This file
└── .gitignore          # Git ignore rules
```

## Custom Decorator

The `@check_available` decorator validates book availability before borrowing:
- Checks if book exists in database
- Verifies book is available (not already borrowed)
- Returns appropriate error if unavailable

## Test Coverage

- ✅ Add author successfully
- ✅ Add book successfully  
- ✅ Display books with author names (JOIN)
- ✅ Borrow available book
- ✅ Prevent borrowing unavailable book
- ✅ Return borrowed book
- ✅ Handle borrowing non-existent book

## Notes

- Authors are auto-created when adding books if they don't exist
- Books track availability with boolean flag (1 = available, 0 = borrowed)
- Foreign key constraint ensures data integrity between authors and books

## Author

Built as part of 10-day Python consolidation practice (Day 54/60)
```
