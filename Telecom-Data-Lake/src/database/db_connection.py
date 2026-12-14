
import os
import psycopg2


def get_connection():

    try:
        connection = psycopg2.connect(
            host="localhost",
            database="telecom_db",
            user="postgres",
            password=os.environ["DB_PASSWORD"],
            port=5173
        )

        return connection

    except Exception as error:
        print("Database connection failed:", error)
        raise


if __name__ == "__main__":

    try:
        connection = get_connection()

        print("PostgreSQL connected successfully!")
        print("Database: telecom_db")
        print("Port: 5173")

        connection.close()

    except Exception:
        print("Please check your database configuration.")
