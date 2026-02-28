import mysql.connector

def get_connection():
   
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="hellome13",
        database="mediatheque_db"
    )