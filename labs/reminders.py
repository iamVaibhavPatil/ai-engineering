"""Replay only. Times are integer minutes after 08:00 on one synthetic day."""
import sqlite3


def connect():
    db = sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE seen(event TEXT PRIMARY KEY);
        CREATE TABLE reminders(task TEXT PRIMARY KEY, due INTEGER, state TEXT);
    """)
    return db


def enqueue(db, event, task, now, delay):
    with db:
        if db.execute("INSERT OR IGNORE INTO seen VALUES(?)", (event,)).rowcount:
            db.execute("INSERT OR IGNORE INTO reminders VALUES(?,?,'waiting')",
                       (task,max(60,now+delay)))


def check(db, task, now, consent, resolved, approved=False):
    with db:
        due,state = db.execute("SELECT due,state FROM reminders WHERE task=?",(task,)).fetchone()
        if state in ("suppressed","would_send") or now < due:
            return state
        if not consent or resolved:
            target = "suppressed"
        elif state == "draft" and approved:
            target = "would_send"
        else:
            target = "draft"
        assert db.execute("UPDATE reminders SET state=? WHERE task=? AND state=?",
                          (target,task,state)).rowcount == 1
        return target


if __name__ == "__main__":
    db = connect()
    for task in ("resolved","revoked","eligible"):
        for event in (task+"1", task+"1", task+"2"):
            enqueue(db,event,task,50,5)
        assert check(db,task,55,True,False) == "waiting"
    assert check(db,"resolved",60,True,True) == "suppressed"
    for task in ("revoked","eligible"):
        assert check(db,task,60,True,False) == "draft"
    restored = sqlite3.connect(":memory:")
    db.backup(restored)
    db.close()
    assert check(restored,"revoked",61,False,False,True) == "suppressed"
    assert check(restored,"eligible",61,True,False,True) == "would_send"
    assert check(restored,"eligible",62,True,False,True) == "would_send"
    print(restored.execute("SELECT * FROM reminders").fetchall())
