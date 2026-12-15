import sqlite3


def main():
    con = sqlite3.connect("custs.db")
    cur = con.cursor()

    # cur.execute(
    #    """
    #  CREATE TABLE custs
    #  (id INTEGER PRIMARY KEY,
    #  name TEXT,
    #  address TEXT,
    #  phone INTEGER)
    # """)
    # cur.execute("""
    #  INSERT INTO custs
    #  VALUES (0, 'Admin', NULL, 475415516)
    # """)

    # con.commit()

    cur.execute("SELECT * FROM custs")
    print(cur.fetchall())

# print(list(filter(lambda x: x % 3, filter(lambda x: x % 5, range(100)))))
