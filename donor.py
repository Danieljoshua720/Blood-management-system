from db import get_connection

def add_donor(name, age, blood_group, phone, city):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO donors (name, age, blood_group, phone, city) VALUES (%s,%s,%s,%s,%s)",
        (name, age, blood_group, phone, city)
    )

    cursor.execute(
        "UPDATE blood_stock SET units = units + 1 WHERE blood_group=%s",
        (blood_group,)
    )

    conn.commit()
    cursor.close()
    conn.close()


def get_donors():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM donors")
    data = cursor.fetchall()

    cursor.close()
    conn.close()
    return data
