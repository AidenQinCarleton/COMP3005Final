import sqlite3

import formater
import init


# Add a new circle
def add_circle(rg_number, name, url):
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('INSERT INTO circle (rg_number, name, url) VALUES (?, ?, ?)', (rg_number, name, url))

    connection.commit()
    connection.close()

# Search circle by rg_number
def search_circle(rg_number):
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM circle WHERE rg_number = ?', (rg_number,))
    result = cursor.fetchone()

    connection.close()

    if result is None:
        return None

    headers = ["rg_number", "name", "url"]
    table = formater.format_table(result, headers)



    return table

# Search circle by name
def search_circle_by_name(name):
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM circle WHERE name = ?', (name,))
    result = cursor.fetchone()

    connection.close()

    if result is None:
        return None

    headers = ["rg_number", "name", "url"]
    table = formater.format_table(result, headers)

    return table

# List all circles
def list_circles():
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM circle')
    result = cursor.fetchall()

    connection.close()

    if result is None:
        return None

    headers = ["rg_number", "name", "url"]
    table = formater.format_table(result, headers)

    return table

# Delete a circle by rg_number
def delete_circle(rg_number):
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('DELETE FROM circle WHERE rg_number = ?', (rg_number,))

    connection.commit()
    connection.close()