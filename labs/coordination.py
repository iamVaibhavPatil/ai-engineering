"""A lease expires while review A is still running. Use a fencing token."""
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("""CREATE TABLE tasks(
    name TEXT PRIMARY KEY, revision INTEGER, owner TEXT,
    epoch INTEGER, expires INTEGER, result TEXT)""")
db.execute("INSERT INTO tasks VALUES('review', 2, NULL, 0, 0, NULL)")


def claim(name, worker, now):
    with db:
        changed = db.execute("""UPDATE tasks SET owner=?, epoch=epoch+1, expires=?
            WHERE name=? AND expires<=? AND result IS NULL""",
            (worker, now+10, name, now))
        if changed.rowcount != 1:
            return None
        return db.execute("SELECT revision, epoch FROM tasks WHERE name=?", (name,)).fetchone()


def submit(name, worker, ticket, now, verdict):
    with db:
        return db.execute("""UPDATE tasks SET result=?
            WHERE name=? AND owner=? AND revision=? AND epoch=?
            AND expires>? AND result IS NULL""",
            (verdict, name, worker, *ticket, now)).rowcount


if __name__ == "__main__":
    a = claim("review", "A", 0)
    assert claim("review", "B", 9) is None
    b = claim("review", "B", 10)
    assert submit("review", "A", a, 11, "approve") == 0
    assert submit("review", "B", b, 12, "reject") == 1
    assert submit("review", "B", b, 13, "approve") == 0
    print(db.execute("SELECT * FROM tasks").fetchall())
