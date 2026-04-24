from backend.db_connection import get_connection

def issue_book(book_id, member_id, due_date):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT available_copies FROM books WHERE book_id=%s",
        (book_id,)
    )

    stock = cursor.fetchone()[0]

    if stock > 0:

        cursor.execute(
            "INSERT INTO book_issues(book_id,member_id,due_date) VALUES(%s,%s,%s)",
            (book_id,member_id,due_date)
        )

        cursor.execute("""
        UPDATE books
        SET available_copies = available_copies - 1
        WHERE book_id=%s
        """,(book_id,))

        conn.commit()

        msg = "Book issued successfully"

    else:
        msg = "Book not available"

    cursor.close()
    conn.close()

    return msg


def return_book(issue_id):

    conn = get_connection()
    cursor = conn.cursor()

    # check valid issue & not already returned
    cursor.execute("""
        SELECT book_id FROM book_issues 
        WHERE issue_id=%s AND return_date IS NULL
    """, (issue_id,))

    result = cursor.fetchone()


    if not result:
        cursor.close()
        conn.close()
        return "Invalid issue ID or already returned"

    book_id = result[0]

    cursor.execute("""
        UPDATE book_issues
        SET return_date = CURRENT_DATE()
        WHERE issue_id = %s
    """, (issue_id,))

    cursor.execute("""
        UPDATE books
        SET available_copies = available_copies + 1
        WHERE book_id = %s
    """, (book_id,))

    conn.commit()

    cursor.close()
    conn.close()

    return "Book returned successfully"
    
def view_issued_books():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT
        book_issues.issue_id,
        books.title,
        members.name,
        book_issues.issue_date,
        book_issues.due_date,
        book_issues.return_date
    FROM book_issues
    JOIN books ON book_issues.book_id = books.book_id
    JOIN members ON book_issues.member_id = members.members_id
    WHERE book_issues.return_date IS NULL
    """

    cursor.execute(query)
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return data
    
def overdue_books():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT
        members.name,
        books.title,
        book_issues.due_date
    FROM book_issues
    JOIN books ON book_issues.book_id = books.book_id
    JOIN members ON book_issues.member_id = members.members_id
    WHERE return_date IS NULL
    AND due_date < CURRENT_DATE()
    """

    cursor.execute(query)
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return data


def top_borrowed_books():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT
        books.title,
        COUNT(book_issues.issue_id) AS borrow_count
    FROM book_issues
    JOIN books ON book_issues.book_id = books.book_id
    GROUP BY books.title
    ORDER BY borrow_count DESC
    LIMIT 5
    """

    cursor.execute(query)

    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return data




def total_available_books():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(available_copies) FROM books")

    total = cursor.fetchone()[0]

    cursor.close()
    conn.close()

    return total