# services/database.py
import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG


class Database:
    """
    Singleton database connection.
    All services share the same connection instance.
    """
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.connection = None
            cls._instance._connect()
        return cls._instance

    def _connect(self):
        try:
            self.connection = mysql.connector.connect(**DB_CONFIG)
            print("Database connected.")
        except Error as e:
            print(f"Database connection error: {e}")
            self.connection = None

    def get_cursor(self, dictionary=True):
        try:
            if self.connection is None or not self.connection.is_connected():
                self._connect()
            if self.connection is None:
                raise RuntimeError("Cannot connect to database.")
            return self.connection.cursor(dictionary=dictionary)
        except Error as e:
            print(f"Cursor error: {e}")
            raise

    def commit(self):
        if self.connection and self.connection.is_connected():
            self.connection.commit()

    def rollback(self):
        if self.connection and self.connection.is_connected():
            self.connection.rollback()

    def close(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()