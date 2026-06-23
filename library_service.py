from database import get_connection

def add_book(title, author):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO books (title, author) VALUES (?, ?)", (title, author))
    conn.commit()
    conn.close()

def list_books():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()
    conn.close()
    return books

def add_member(name):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO members (name) VALUES (?)", (name,))
    conn.commit()
    conn.close()

def borrow_book(book_id, member_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO loans (book_id, member_id) VALUES (?, ?)", (book_id, member_id))
    conn.commit()
    conn.close()