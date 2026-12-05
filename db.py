import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Secondnqv3306!",
        database="HomeServices"
    )