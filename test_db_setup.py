from src.database import get_db_connection, execute_query
import os
from dotenv import load_dotenv

load_dotenv()

def test_connection():
    print("Testing connection with:")
    print(f"Host: {os.getenv('DB_HOST')}")
    print(f"User: {os.getenv('DB_USER')}")
    print(f"DB: {os.getenv('DB_NAME')}")
    # print(f"Pass: {os.getenv('DB_PASSWORD')}") # Don't print password to logs

    conn = get_db_connection()
    if conn:
        print("Successfully connected!")
        conn.close()
        
        df = execute_query("SELECT * FROM products LIMIT 5;")
        if isinstance(df, str):
            print(f"Query failed: {df}")
        else:
            print("Query successful!")
            print(df)
    else:
        print("Failed to connect.")

if __name__ == "__main__":
    test_connection()
