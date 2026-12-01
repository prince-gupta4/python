import sqlite3

conn = sqlite3.connect("student.db")
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS student")
cur.execute("CREATE TABLE student (id INTEGER, name TEXT, marks INTEGER)")

cur.execute("INSERT INTO student VALUES (1, 'Rahul', 80)")
cur.execute("INSERT INTO student VALUES (2, 'Amit', 65)")
cur.execute("INSERT INTO student VALUES (3, 'Priya', 90)")

conn.commit()

cur.execute("SELECT * FROM student")
rows = cur.fetchall()

for row in rows:
    print(row)

conn.close()
