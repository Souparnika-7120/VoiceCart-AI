import sqlite3


DATABASE_NAME = "voicecart.db"


def get_connection():
    """
    Create and return a connection to the SQLite database.
    """
    connection = sqlite3.connect(DATABASE_NAME)

    # Allows us to access columns using their names
    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():
    """
    Create the shopping_items table if it does not already exist.
    """

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS shopping_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item TEXT NOT NULL UNIQUE,
            quantity INTEGER NOT NULL,
            unit TEXT NOT NULL,
            category TEXT NOT NULL
        )
    """)

    connection.commit()

    connection.close()


if __name__ == "__main__":

    initialize_database()
    connection=get_connection()
    cursor=connection.cursor()
    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type='table'
    """)
    tables=cursor.fetchall()
    print("Dtabase tables:")
    for table in tables:
        print(table["name"])
    connection.close()

    