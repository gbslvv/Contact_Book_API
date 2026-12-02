import sqlite3

connection = sqlite3.connect("contacts.db")
cursor = connection.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS contacts(
 id  INTEGER PRIMARY KEY ,
 name TEXT NOT NULL ,
 phone  TEXT NOT NULL)
              """ )
connection.commit()

connection.close()