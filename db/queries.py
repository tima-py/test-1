create_products_table = """
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name_product TEXT NOT NULL,
        price INTEGER,
        description TEXT
    )
"""

insert_product = "INSERT INTO products (name_product, price, description) VALUES (?, ?, ?)"

select_product = 'SELECT name_product, price, description FROM products'