from fastapi import FastAPI
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="app_user",
    password="secret",
    database="app_db",
    autocommit=False
)

cursor = conn.cursor(dictionary=True)



# app = FastAPI()

# @app.post('/records')
# def post_records():
#     pass

# if __name__ == '__main__':
#     import uvicorn
#     uvicorn.run("main:app", host="127.0.0.1", port=8002, reload=True)