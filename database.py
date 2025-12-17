import sqlite3
import os

DB_Name = os.getenv("TEST_DB","Library.db")

def get_connection():
    return sqlite3.connect(DB_Name)
def create_table():
    conn= get_connection()
    cursor = conn.cursor()
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS authors(
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       name TEXT NOT NULL
                   )
                   """)
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS books(
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       title TEXT NOT NULL,
                       author_id INTEGER NOT NULL,
                       available INTEGER DEFAULT 1,
                       FOREIGN KEY (author_id) REFERENCES authors(id)
                   )
                   """)
    conn.commit()
    conn.close()

def close_all_connections():
    """Force close any remaining connections"""
    import gc
    gc.collect()

create_table()

def get_author_id_by_name(author_name):
    conn= get_connection()
    cursor = conn.cursor()
    
    result = cursor.execute("""
                   SELECT * FROM authors WHERE name = ?
                   """,(author_name,)).fetchone()
    conn.commit()
    conn.close()
    return result
def get_author_name_by_id(author_id):
    conn= get_connection()
    cursor = conn.cursor()
    
    result = cursor.execute("""
                   SELECT * FROM authors WHERE id = ?
                   """,(author_id,)).fetchone()
    conn.commit()
    conn.close()
    return result
def delete_author_by_id(author_id):
    if get_author_name_by_id(author_id) == None:
        print(f"This id {author_id} does not exist. ")
        return False
    
    conn= get_connection()
    cursor = conn.cursor()
    result = cursor.execute("""
                   DELETE FROM authors WHERE id = ?
                   """,(author_id,))
    conn.commit()
    conn.close()
    return True
def add_author(author_name):
    conn= get_connection()
    cursor = conn.cursor()
    chech_author = get_author_id_by_name(author_name)
    if chech_author == None:
        cursor.execute("""
                    INSERT INTO authors (name) 
                    VALUES(?)
                    """,(author_name,))
        conn.commit()
        conn.close()
        return True
    print(f"The author you wanna insert already exists with id {chech_author[0]}")
    conn.commit()
    conn.close()
    return chech_author[0]
def get_all_author():
    conn= get_connection()
    cursor = conn.cursor()
    result = cursor.execute("""
                SELECT * FROM authors
                """).fetchall()
    conn.commit()
    conn.close()
    return result


def add_book(title, author_name):
    conn= get_connection()
    cursor = conn.cursor()
    check = get_author_id_by_name(author_name)
    if check == None:
        add_author(author_name)
        
        
        
    check = get_author_id_by_name(author_name)
    data = cursor.execute("""
                   SELECT * from books WHERE title =? AND author_id = ?
                   """,(title,check[0])).fetchone()
    if data != None:
        print(f"Book with title {title} and wuthor {author_name} already exists.")
        return 
    
    result = get_author_id_by_name(author_name)
    if not result:
        add_author(author_name)
        
    result = get_author_id_by_name(author_name)
    author_id = result[0]
    conn= get_connection()
    cursor = conn.cursor()
    cursor.execute("""
                   INSERT INTO books (title , author_id, available)
                   VALUES (?,?,?)
                   """,(title , author_id , 1)
                   )
    conn.commit()
    conn.close()
    return True
def delete_book_by_id(book_id):
    conn= get_connection()
    cursor = conn.cursor()
    result = get_book_by_id(book_id)
    if result == None:
        print("No such book in database.")
        return False
    cursor.execute("""
                   DELETE FROM books WHERE id = ?
                   """,(book_id,))
    conn.commit()
    conn.close()
    return True
def get_book_by_id(book_id):
    conn= get_connection()
    cursor = conn.cursor()
    result = cursor.execute("""
                   SELECT * FROM books WHERE id = ?
                   """,(book_id,)).fetchone()
    conn.commit()
    conn.close()
    return result
def get_book_by_name(book_name):
    conn= get_connection()
    cursor = conn.cursor()
    result = cursor.execute("""
                   SELECT * FROM books WHERE id = ?
                   """,(book_name,)).fetchone()
    conn.commit()
    conn.close()
    return result
def get_all_books():
    conn= get_connection()
    cursor = conn.cursor()
    result = cursor.execute("""
                SELECT * FROM books
                """).fetchall()
    if result == None:
        return f"error : the database of books is empty"
    
    return result
def get_all_books_joined():
    conn = get_connection()
    cursor = conn.cursor()
    result = cursor.execute('''
        SELECT books.id, books.title, authors.name, books.available
        FROM books
        JOIN authors ON books.author_id = authors.id
    ''').fetchall()
    if result == None:
        return f"error : the database of books is empty"
    in_dic=[{"id":i[0], "Book":i[1], "Author" : i[2], "Available": True if i[3] == 1 else False} for i in result]
    
        
    return in_dic
def check_available(func):
    def wrapper(book_id):
        result = get_book_by_id(book_id)
        print(f"Here1: {result}")
        if result == None:
            return {"error" : "The book was not in database"}
        if result[3] == 1:
            return func(book_id)
        else: return False
    return wrapper
        

@check_available
def borrow(book_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
                       UPDATE books SET available = 0 WHERE id = ?
                       """,(book_id,))
    conn.commit()
    conn.close()
    return True
def return_book(book_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
                   UPDATE books SET available = 1 WHERE id = ?
                   """,(book_id,))
    conn.commit()
    conn.close()
    return True   
 