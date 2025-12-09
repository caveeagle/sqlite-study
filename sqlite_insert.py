
import sqlite3

new_id = 12
new_author = "Cave Eagle"
new_quote = "Life is hard, but sort"

with sqlite3.connect("study_db.sqlite") as conn:
    
    conn.row_factory = sqlite3.Row
    
    cursor = conn.cursor()

    # 1. Пытаемся вставить запись с конкретным ID
    try:
        cursor.execute(
            """
            INSERT INTO quotation (ID, author, quote)
            VALUES (?, ?, ?)
            """,
            (new_id, new_author, new_quote)
        )
        print("Insert executed successfully.")
    except sqlite3.IntegrityError as e:
        print("Insert failed:", e)

    # 2. Проверяем, действительно ли запись существует по этому ID
    cursor.execute("SELECT * FROM quotation WHERE ID = ?", (new_id,))
    row = cursor.fetchone()

    if row:
        print("Record found:")
        print(f"ID={row['ID']}, author={row['author']}, quote=\"{row['quote']}\"")
    else:
        print("No record found with this ID.")
