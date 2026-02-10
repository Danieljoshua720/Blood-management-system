from db import get_connection

def get_stock():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM blood_stock")
    stock = cursor.fetchall()

    cursor.close()
    conn.close()
    return stock


def issue_blood(blood_group):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE blood_stock SET units = units - 1 WHERE blood_group=%s AND units > 0",
        (blood_group,)
    )

    conn.commit()
    cursor.close()
    conn.close()
