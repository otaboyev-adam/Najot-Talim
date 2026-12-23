import os
import psycopg2
from faker import Faker
import random

def main():
    conn_params = {
        "host": "localhost",
        "port": "5433",
        "user": "admin",
        "password": os.getenv("POSTGRES_PASSWORD", "your_password"),
        "database": "mydb"
    }

    try:
        conn = psycopg2.connect(**conn_params)
        conn.autocommit = True
        cur = conn.cursor()
        print("Connected to PostgreSQL database successfully.")

        # Create tables
        tables = [
            """
            CREATE TABLE IF NOT EXISTS customers (
                id SERIAL PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                phone VARCHAR(50),
                city VARCHAR(100)
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS categories (
                id SERIAL PRIMARY KEY,
                name VARCHAR(255) NOT NULL
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS products (
                id SERIAL PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                category_id INTEGER REFERENCES categories(id),
                price NUMERIC(10, 2) NOT NULL
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS employees (
                id SERIAL PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                role VARCHAR(100) DEFAULT 'Sotuvchi'
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS suppliers (
                id SERIAL PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                contact_info TEXT
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS warehouses (
                id SERIAL PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                location VARCHAR(255)
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS regions (
                id SERIAL PRIMARY KEY,
                province VARCHAR(100) NOT NULL,
                city VARCHAR(100) NOT NULL
            )
            """
        ]
        
        for query in tables:
            cur.execute(query)
        print("Tables created successfully.")

        # Insert dummy data
        fake = Faker()

        # Customers
        print("Inserting customers...")
        for _ in range(10):
            cur.execute(
                "INSERT INTO customers (name, phone, city) VALUES (%s, %s, %s)",
                (fake.name(), fake.phone_number()[:50], fake.city()[:100])
            )

        # Categories
        print("Inserting categories...")
        categories = ['Electronics', 'Clothing', 'Food', 'Furniture', 'Books']
        for cat in categories:
            cur.execute("INSERT INTO categories (name) VALUES (%s)", (cat,))

        # Products
        print("Inserting products...")
        for _ in range(20):
            cur.execute(
                "INSERT INTO products (name, category_id, price) VALUES (%s, %s, %s)",
                (fake.word().capitalize() + " " + fake.word().capitalize(), random.randint(1, 5), round(random.uniform(5.0, 500.0), 2))
            )

        # Employees
        print("Inserting employees...")
        for _ in range(5):
            cur.execute("INSERT INTO employees (name) VALUES (%s)", (fake.name(),))

        # Suppliers
        print("Inserting suppliers...")
        for _ in range(5):
            cur.execute("INSERT INTO suppliers (name, contact_info) VALUES (%s, %s)", (fake.company(), fake.email()))

        # Warehouses
        print("Inserting warehouses...")
        for _ in range(3):
            cur.execute("INSERT INTO warehouses (name, location) VALUES (%s, %s)", (f"Warehouse-{random.randint(1, 100)}", fake.address().replace('\n', ', ')[:255]))

        # Regions
        print("Inserting regions...")
        for _ in range(7):
            cur.execute("INSERT INTO regions (province, city) VALUES (%s, %s)", (fake.state()[:100], fake.city()[:100]))

        print("Data inserted successfully.")

        cur.close()
        conn.close()
        print("Connection closed.")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == '__main__':
    main()
