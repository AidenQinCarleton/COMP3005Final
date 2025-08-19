import sqlite3

import init
import formater

# Add a new VA
def add_va(name):
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('INSERT INTO VA (name) VALUES (?)', (name,))
    va_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return va_id


# Search VA by name
def search_va(name):
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM VA WHERE name = ?', (name,))
    result = cursor.fetchone()

    connection.close()

    if result is None:
        return None

    headers = ["id", "name"]
    table = formater.format_table(result, headers)

    return table

# Search VA by ID
def search_va_by_id(id):
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM VA WHERE id = ?', (id,))
    result = cursor.fetchone()

    connection.close()

    if result is None:
        return None

    headers = ["id", "name"]
    table = formater.format_table(result, headers)

    return table

# List all VAs
def list_vas():
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM VA')
    result = cursor.fetchall()

    connection.close()

    if result is None:
        return None

    headers = ["id", "name"]
    table = formater.format_table(result, headers)

    return table

# Delete a VA by ID
def delete_va(id):
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('DELETE FROM VA WHERE id = ?', (id,))

    connection.commit()
    connection.close()