import sqlite3
connection = sqlite3.connect('scores.db')
cursor = connection.cursor()

command1 = """CREATE TABLE IF NOT EXISTS player (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL)
"""


command2 = """CREATE TABLE IF NOT EXISTS scores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            player INTEGER,
            FOREIGN KEY (player) REFERENCES player(id)
"""

cursor.execute(command1)
cursor.execute(command2)
connection.commit()
connection.close()

