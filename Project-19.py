import sqlite3

con = sqlite3.connect("student.db")
cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS student (
    id INTEGER,
    name TEXT
)
""")

cur.execute(
    "INSERT INTO student VALUES (?, ?)",
    (1, "Moriom Akter")
)

con.commit()

cur.execute("SELECT * FROM student")

for row in cur.fetchall():
    print(row)

con.close()