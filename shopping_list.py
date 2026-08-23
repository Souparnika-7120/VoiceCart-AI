from backend.database import get_connection

class ShoppingListManager:
    def __init__(self):
       """
       Initialize the shopping list manager.
       The shopping list is now stored in SQLite
       instead of only in memory.
       """
       self.initialize_database()
    def initialize_database(self):
        """
        Create the shopping_items table if it does not exist.
        """
        connection=get_connection()
        cursor=connection.cursor()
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
    def add_item(self,item,quantity,unit,category="others"):
        """
        Add a new item to the shopping list.
        If the item already exists,increase its quantity.
        """
        item=item.lower().strip()
        connection=get_connection()
        cursor=connection.cursor()
        #Check if item already exists
        cursor.execute(
            """
            SELECT *
            FROM shopping_items
            WHERE LOWER(item) = ?
            """,
            (item,)
        )
        existing_item=cursor.fetchone()
        if existing_item:
            new_quantity=existing_item["quantity"]+quantity
            cursor.execute(
                """
                UPDATE shopping_items
                SET quantity = ?,
                    unit = ?,
                    category = ?
                WHERE id = ?
                """,
                (
                    new_quantity,
                    unit,
                    category,
                    existing_item["id"]
                )
            )
            connection.commit()
            cursor.execute(
                """
                SELECT *
                FROM shopping_items
                WHERE id = ?
                """,
                (existing_item["id"],)
            )
            updated_item=dict(cursor.fetchone())
            connection.close()
            return updated_item
        cursor.execute(
            """
            INSERT INTO shopping_items
            (item, quantity, unit, category)
            VALUES (?, ?, ?, ?)
            """,
            (
                item,
                quantity,
                unit,
                category
            )
        )
        connection.commit()
        item_id=cursor.lastrowid
        cursor.execute(
            """
            SELECT *
            FROM shopping_items
            WHERE id = ?
            """,
            (item_id,)
        )
        new_item=dict(cursor.fetchone())
        connection.close()
        return new_item
    
    def update_item(self,item,quantity):
        """
        Update the quantity of an existing shopping-list item.
        """
        item=item.lower().strip()
        connection=get_connection()
        cursor=connection.cursor()
        cursor.execute(
            """
            SELECT *
            FROM shopping_items
            WHERE LOWER(item) = ?
            """,
            (item,)
        )
        existing_item=cursor.fetchone()
        if not existing_item:
            connection.close()
            return{
                "success":False,
                "message":f"{item} was not found in shopping list"
            }
        cursor.execute(
            """
            UPDATE shopping_items
            SET quantity = ?
            WHERE id = ?
            """,
            (
                quantity,
                existing_item["id"]
            )
        )
        connection.commit()
        cursor.execute(
            """
            SELECT *
            FROM shopping_items
            WHERE id = ?
            """,
            (existing_item["id"],)
        )
        updated_item=dict(cursor.fetchone())
        connection.close()
        return{
            "success":True,
            "message":f"{item} quantity updated successfully",
            "item":updated_item
        }
        
    def search_item(self,item):
        """
        Search for an item in the shopping list.
        Supports exact and partial matching.
        """
        item=item.lower().strip()
        connection=get_connection()
        cursor=connection.cursor()
        cursor.execute(
            """
            SELECT *
            FROM shopping_items
            WHERE LOWER(item) LIKE ?
            """,
            (f"%{item}%",)
        )
        existing_item=cursor.fetchone()
        connection.close()
        if existing_item:
            return{
                "success":True,
                "message":f"{existing_item['item']} found in shopping list",
                "item":dict(existing_item)
            }
        return{
            "success":False,
            "message":f"{item} was not found in shopping list",
            "item":None
        }
        
    def remove_item(self,item):
        """
        Remove an item from the shopping list.
        """
        item=item.lower().strip()
        connection=get_connection()
        cursor=connection.cursor()
        cursor.execute(
            """
            SELECT *
            FROM shopping_items
            WHERE LOWER(item) = ?
            """,
            (item,)
        )
        existing_item=cursor.fetchone()
        if not existing_item:
            connection.close()
            return{
                "success":False,
                "message":f"{item} was not found in shopping list"
            }
        cursor.execute(
            """
            DELETE FROM shopping_items
            WHERE id = ?
            """,
            (existing_item["id"],)
        )
        connection.commit()
        connection.close()
        return{
            "success":True,
            "message":f"{item} remoed successfully"
        }
        
    def get_items(self):
        """
        Return all shopping-list items.
        """
        connection=get_connection()
        cursor=connection.cursor()
        cursor.execute(
            """
            SELECT *
            FROM shopping_items
            ORDER BY id
            """
        )
        rows=cursor.fetchall()
        connection.close()
        return[
            dict(row)
            for row in rows
        ]
    
    def clear_items(self):
        """
        Clear all items from the shopping list.
        """
        connection = get_connection()

        cursor = connection.cursor()

        cursor.execute(
            """
            DELETE FROM shopping_items
            """
        )

        connection.commit()

        connection.close()

        return {
            "success": True,
            "message": "Shopping list cleared successfully"
        }
#Testing the Shopping list manager
if __name__=="__main__":
    manager=ShoppingListManager()  
    print("Current shopping list:")

    print(manager.get_items())

    print("\nAdding milk...")

    print(
        manager.add_item(
            "milk",
            2,
            "bottles",
            "groceries"
        )
    )

    print("\nAdding shampoo...")

    print(
        manager.add_item(
            "shampoo",
            1,
            "bottle",
            "personal_care"
        )
    )

    print("\nCurrent shopping list:")

    print(manager.get_items())