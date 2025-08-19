import sqlite3

import init
import formater

# List VA by circle
def list_va_by_circle(circle_id):
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('SELECT VA.id, VA.name FROM VA, work_for WHERE work_for.circle_id = ? AND work_for.va_id = VA.id', (circle_id,))
    result = cursor.fetchall()

    connection.close()

    header = ["id", "name"]
    table = formater.format_table(result, header)

    return table

# Add a new work_for
def add_work_for(va_id, circle_id):
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    # Check if the VA is already working for the circle
    cursor.execute('SELECT * FROM work_for WHERE va_id = ? AND circle_id = ?', (va_id, circle_id))
    result = cursor.fetchone()
    if result:
        return

    cursor.execute('INSERT INTO work_for (va_id, circle_id) VALUES (?, ?)', (va_id, circle_id))

    connection.commit()
    connection.close()

# Delete a work_for by va_id
def delete_work_for(va_id):
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('DELETE FROM work_for WHERE va_id = ?', (va_id,))

    connection.commit()
    connection.close()

# Delete a work_for by circle_id
def delete_work_for_by_circle(circle_id):
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('DELETE FROM work_for WHERE circle_id = ?', (circle_id,))

    connection.commit()
    connection.close()