from backend.db_connection import get_connection


def add_book(title, author, category, total_copies):

    conn = get_connection()
    cursor = conn.cursor()

    # check if book already exists
    cursor.execute("""
        SELECT book_id, total_copies, available_copies
        FROM books
        WHERE title=%s AND author=%s AND category=%s
    """, (title, author, category))

    result = cursor.fetchone()

    if result:
        book_id, total, available = result

        # update existing book
        cursor.execute("""
            UPDATE books
            SET total_copies = total_copies + %s,
                available_copies = available_copies + %s
            WHERE book_id=%s
        """, (total_copies, total_copies, book_id))

        msg = "Book already exists copies updated"

    else:
        # insert new book
        cursor.execute("""
            INSERT INTO books (title, author, category, total_copies, available_copies)
            VALUES (%s,%s,%s,%s,%s)
        """, (title, author, category, total_copies, total_copies))

        msg = "New book added"

    conn.commit()
    cursor.close()
    conn.close()
    return msg
    
def update_book(book_id,title,author,category,total_copies):
    
    conn= get_connection()
    cursor=conn.cursor()
    query="""
    UPDATE books 
    SET title=%s,author=%s,category=%s,total_copies=%s
    WHERE book_id=%s
    
    """
    cursor.execute(query,(title,author,category,total_copies,book_id))
    conn.commit()
    
    cursor.close()
    conn.close()
    
def delete_book(book_id):
    conn= get_connection()
    cursor=conn.cursor()
    query = "DELETE FROM books WHERE book_id=%s"
    cursor.execute(query,(book_id,))
    conn.commit()
    cursor.close()
    conn.close()
def view_books():
    conn= get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM books")
    book=cursor.fetchall()
    cursor.close()
    conn.close()
    return book

def search_book(Key):
    conn= get_connection()
    cursor=conn.cursor(dictionary=True)
    query = """
    SELECT * FROM books
    WHERE title LIKE %s OR author LIKE %s OR category LIKE %s
    """

    cursor.execute(query, (f"%{Key}%", f"%{Key}%", f"%{Key}%"))
    results = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return results




