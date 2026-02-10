from db import get_connection

def admin_login(username, password):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM admin WHERE username=%s AND password=%s"
    cursor.execute(query, (username, password))
    admin = cursor.fetchone()

    cursor.close()
    conn.close()
    return admin
