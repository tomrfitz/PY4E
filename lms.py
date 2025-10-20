import json
import sqlite3

conn = sqlite3.connect("lmsdb.sqlite")
cur = conn.cursor()

cur.executescript(
    """
    DROP TABLE IF EXISTS User;
    DROP TABLE IF EXISTS Course;
    DROP TABLE IF EXISTS Member;
    
    CREATE TABLE User (
        id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
        user TEXT UNIQUE
    );

    CREATE TABLE Course (
        id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
        course TEXT UNIQUE
    );

    CREATE TABLE Member (
        user_id INTEGER,
        course_id INTEGER,
        role INTEGER,
        PRIMARY KEY (user_id, course_id)
    );    
"""
)

fname = "roster_data.json"
str_data = open(fname).read()
json_data = json.loads(str_data)

for entry in json_data:
    user = entry[0]
    course = entry[1]
    role = entry[2]

    cur.execute(
        """INSERT OR IGNORE INTO User (user)
        VALUES ( ? )""",
        (user,),
    )

    cur.execute("SELECT id FROM User WHERE user = ? ", (user,))
    user_id = cur.fetchone()[0]

    cur.execute(
        """INSERT OR IGNORE INTO Course (course)
        VALUES ( ? )""",
        (course,),
    )

    cur.execute("SELECT id FROM Course WHERE course = ? ", (course,))
    course_id = cur.fetchone()[0]

    cur.execute(
        """INSERT OR REPLACE INTO Member (user_id, course_id, role)
        VALUES ( ?, ?, ? )""",
        (user_id, course_id, role),
    )

    conn.commit()
