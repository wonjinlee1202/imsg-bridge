import sqlite3
conn = sqlite3.connect("file:" + "/Users/wonjinlee/Library/Messages/chat.db" + "?mode=ro", uri=True)
cur = conn.cursor()
cur.execute("""
             SELECT message.text, handle.id, message.date
             FROM message
             LEFT JOIN handle ON message.handle_id = handle.ROWID
             ORDER BY message.date DESC
             LIMIT 10
             """)
for row in cur.fetchall():
    print(row)