import sqlite3


DB_NAME = "bober.db"

conn = sqlite3.connect(DB_NAME)  # подключение
cursor = conn.cursor()

cursor.execute("SELECT name FROM actors;")
print(cursor.fetchall())

conn.close()