import sqlite3

import init

import formater

# Add a new product
def add_product(rj_number, title, url, circle_id, price):
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('INSERT INTO product (rj_number, title, url, circle_id, price) VALUES (?, ?, ?, ?, ?)', (rj_number, title, url, circle_id, price))

    connection.commit()
    connection.close()

# Search product by rj_number
def search_product(rj_number):
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM product WHERE rj_number = ?', (rj_number,))
    result = cursor.fetchone()

    connection.close()

    if result is None:
        return None

    headers = ["rj_number", "title", "url", "circle_id", "price"]
    table = formater.format_table(result, headers)

    return table

# Search product by title
def search_product_by_title(title):
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM product WHERE title = ?', (title,))
    result = cursor.fetchone()

    connection.close()

    if result is None:
        return None

    headers = ["rj_number", "title", "url", "circle_id", "price"]
    table = formater.format_table(result, headers)

    return table

# List all products
def list_products():
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM product')
    result = cursor.fetchall()

    connection.close()

    if result is None:
        return None

    headers = ["rj_number", "title", "url", "circle_id", "price"]
    table = formater.format_table(result, headers)

    return table

# List products that belong to a circle
def list_products_by_circle(circle_id):
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM product WHERE circle_id = ?', (circle_id,))
    result = cursor.fetchall()

    connection.close()

    if result is None:
        return None

    headers = ["rj_number", "title", "url", "circle_id", "price"]
    table = formater.format_table(result, headers)

    return table

# Delete a product by rj_number
def delete_product(rj_number):
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('DELETE FROM product WHERE rj_number = ?', (rj_number,))

    connection.commit()
    connection.close()

# Delete a product by circle_id
def delete_product_by_circle(circle_id):
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('DELETE FROM product WHERE circle_id = ?', (circle_id,))

    connection.commit()
    connection.close()