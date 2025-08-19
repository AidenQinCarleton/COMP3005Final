import sqlite3

import init
import formater

# list product by va
def list_products_by_va(va_id):
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM product_va WHERE va_id = ?', (va_id,))
    result = cursor.fetchall()

    # Get the product name
    products = []
    for product_id in result:
        cursor.execute('SELECT * FROM product WHERE rj_number = ?', (product_id[0],))
        product = cursor.fetchone()
        if product is not None:
            products.append(product[0])

    connection.close()

    header = ["rj_number", "title", "url", "circle_id", "price"]
    table = formater.format_table(products, header)

    return table

# list va by product
def list_vas_by_product(product_id):
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('SELECT va_id FROM product_va WHERE product_id = ?', (product_id,))
    result = cursor.fetchall()

    # Get the VA name
    vas = []
    for va_id in result:
        cursor.execute('SELECT * FROM VA WHERE id = ?', (va_id[0],))
        va = cursor.fetchone()
        if va is not None:
            vas.append(va)

    connection.close()

    header = ["id", "name"]
    table = formater.format_table(vas, header)

    return table


# Add a new product_va
def add_product_va(product_id, va_id):
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('INSERT INTO product_va (product_id, va_id) VALUES (?, ?)', (product_id, va_id))

    connection.commit()
    connection.close()

# Delete a product_va by product_id
def delete_product_va(product_id):
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('DELETE FROM product_va WHERE product_id = ?', (product_id,))

    connection.commit()
    connection.close()

# Delete a product_va by va_id
def delete_product_va_by_va(va_id):
    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    cursor.execute('DELETE FROM product_va WHERE va_id = ?', (va_id,))

    connection.commit()
    connection.close()