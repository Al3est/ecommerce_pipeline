import os
import time
import random
import psycopg2
from faker import Faker
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()
# Config
DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("POSTGRES_DB")
DB_USER = os.getenv("POSTGRES_USER")
DB_PASS = os.getenv("POSTGRES_PASSWORD")

fake = Faker()

def create_table(curr):
    query = """
    CREATE TABLE IF NOT EXISTS transactions (
        transaction_id SERIAL PRIMARY KEY,
        user_id INT,
        product_name VARCHAR(100),
        amount DECIMAL(10, 2),
        ip_address VARCHAR(20),
        transaction_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        status VARCHAR(20)
    );
    """
    curr.execute(query)

def generate_data():
    try:
        conn = psycopg2.connect(host=DB_HOST, database=DB_NAME, user=DB_USER, password=DB_PASS)
        conn.autocommit = True
        curr = conn.cursor()
        create_table(curr)
        print("Connected to DB and Table Ready...")

        while True:
            # Simulate generic e-commerce data
            t_user_id = random.randint(1, 1000)
            t_product = fake.word()
            t_amount = round(random.uniform(10.0, 500.0), 2)
            t_ip = fake.ipv4()
            t_status = random.choice(['COMPLETED', 'PENDING', 'FAILED', 'REFUNDED'])
            
            sql = """INSERT INTO transactions (user_id, product_name, amount, ip_address, status) 
                     VALUES (%s, %s, %s, %s, %s)"""
            curr.execute(sql, (t_user_id, t_product, t_amount, t_ip, t_status))
            
            print(f"[{datetime.now()}] Inserted: {t_product} - ${t_amount}")
            
            time.sleep(5)

    except Exception as e:
        print(f"Error: {e}")
    finally:
        if conn: conn.close()

if __name__ == "__main__":
    generate_data()