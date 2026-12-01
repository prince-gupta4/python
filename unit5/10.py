import sqlite3

conn = sqlite3.connect("student.db")
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS student")
cur.execute("CREATE TABLE student (id INTEGER, name TEXT, marks INTEGER)")

cur.execute("INSERT INTO student VALUES (1, 'Rahul', 80)")
cur.execute("INSERT INTO student VALUES (2, 'Amit', 65)")
cur.execute("INSERT INTO student VALUES (3, 'Priya', 90)")
cur.execute("INSERT INTO student VALUES (4, 'Neha', 75)")
cur.execute("INSERT INTO student VALUES (5, 'Karan', 85)")

conn.commit()

cur.execute("SELECT * FROM student")

print("fetchone():")
print(cur.fetchone())

print("fetchmany(2):")
print(cur.fetchmany(2))

print("fetchall():")
print(cur.fetchall())

conn.close()
