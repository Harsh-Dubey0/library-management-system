from backend.db_connection import get_connection


def add_member(name, email):
    conn= get_connection()
    cursor=conn.cursor()
    
    query="""
    INSERT INTO members(name,email)
    VALUES(%s,%s)
    
    """
    try:
        cursor.execute(query,(name,email))
        conn.commit()
    except Exception as e:
        print(e)
    
    cursor.close()
    conn.close()
    
    
def update_member(member_id, name, email, status):
    conn= get_connection()
    cursor=conn.cursor()
    
    query="""
    UPDATE members
    SET name=%s,email=%s,status=%s
    WHERE member_id=%s
    """
    cursor.execute(query,(name,email,status,member_id))
    conn.commit()
    
    cursor.close()
    conn.close()
    
    
def delete_member(member_id):
    conn= get_connection()
    cursor=conn.cursor()
    
    query = "DELETE FROM members WHERE member_id=%s"
    cursor.execute(query,(member_id,))
    conn.commit()

    cursor.close()
    conn.close()
    
    
def view_members():
    conn= get_connection()
    cursor=conn.cursor(dictionary=True)
    
    cursor.execute("SELECT * FROM members")
    members=cursor.fetchall()
    
    cursor.close()
    conn.close()
    return members

def  view_active_members(): 
    conn= get_connection()
    cursor=conn.cursor(dictionary=True)
    
    query = """
    SELECT * FROM members 
    WHERE status='active'
    """
    
    cursor.execute(query)
    active_members=cursor.fetchall()
    
    cursor.close()
    conn.close()

    return active_members
    

