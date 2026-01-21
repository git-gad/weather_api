from mysql.connector.pooling import MySQLConnectionPool
import os

pool = MySQLConnectionPool(
    pool_name='main_pool',
    pool_size=10,
    host=os.getenv('MYSQL_HOST'),
    port=os.getenv('MYSQL_PORT'),
    user=os.getenv('MYSQL_USER'),
    password=os.getenv('MYSQL_PASSWORD'),
    database=os.getenv('MYSQL_DB')
    )

def get_conn():
    conn = pool.get_connection()
    try:
        yield conn
    finally:
        conn.close()
    
