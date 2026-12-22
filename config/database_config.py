import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="chitra",
        password="vennela@7",  # Replace with your actual password
        database="flight"
    )
