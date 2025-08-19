import sqlite3

# Database name
DB_NAME = 'ASMR.db'

def init_db():
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    # Create a table called 'circle' if it doesn't exist
    cursor.execute('\n'
                   '        CREATE TABLE IF NOT EXISTS circle (\n'
                   '            rg_number TEXT PRIMARY KEY,\n'
                   '            name TEXT NOT NULL,\n'
                   '            url TEXT NOT NULL\n'
                   '        )\n'
                   '    ')

    # Create a table called 'product' if it doesn't exist
    cursor.execute('\n'
                   '        CREATE TABLE IF NOT EXISTS product (\n'
                   '            rj_number TEXT PRIMARY KEY,\n'
                   '            title TEXT NOT NULL,\n'
                   '            url TEXT NOT NULL,\n'
                   '            circle_id TEXT NOT NULL,\n'
                   '            price TEXT NOT NULL,\n'
                   '            FOREIGN KEY (circle_id) REFERENCES circle(rg_number)\n'
                   '        )\n'
                   '    ')

    # Create a table called 'VA' if it doesn't exist
    cursor.execute('\n'
                   '        CREATE TABLE IF NOT EXISTS VA (\n'
                   '            id INTEGER PRIMARY KEY AUTOINCREMENT,\n'
                   '            name TEXT NOT NULL\n'
                   '        )\n'
                   '    ')

    # Create a table called 'product_va' if it doesn't exist
    cursor.execute('\n'
                   '        CREATE TABLE IF NOT EXISTS product_va (\n'
                   '            product_id TEXT NOT NULL,\n'
                   '            va_id INTEGER NOT NULL,\n'
                   '            PRIMARY KEY (product_id, va_id),\n'
                   '            FOREIGN KEY (product_id) REFERENCES product(rj_number),\n'
                   '            FOREIGN KEY (va_id) REFERENCES VA(id)\n'
                   '        )\n'
                   '    ')

    # Create a table called 'work_for' if it doesn't exist
    cursor.execute('\n'
                   '        CREATE TABLE IF NOT EXISTS work_for (\n'
                   '            circle_id TEXT NOT NULL,\n'
                   '            va_id INTEGER NOT NULL,\n'
                   '            PRIMARY KEY (circle_id, va_id),\n'
                   '            FOREIGN KEY (circle_id) REFERENCES circle(rg_number),\n'
                   '            FOREIGN KEY (va_id) REFERENCES VA(id)\n'
                   '        )\n'
                   '    ')


    connection.commit()
    connection.close()

    # print('Database initialized')