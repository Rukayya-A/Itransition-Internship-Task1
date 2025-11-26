import re, json, sqlite3

# File Cleaning
raw = open("task1_d.json", "r", encoding="utf-8").read()
clean = re.sub(r':(\w+)\s*=>', r'"\1": ', raw)
data = json.loads(clean)
json.dump(data, open("task1_c.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)

# Ingestion
conn = sqlite3.connect("task1.db")
cur = conn.cursor()

cur.execute("""CREATE TABLE books (
    id TEXT PRIMARY KEY,
    title TEXT,
    author TEXT,
    genre TEXT,
    publisher TEXT,
    year INT,
    price TEXT
)""")

for b in data:
    cur.execute("INSERT INTO books VALUES (?,?,?,?,?,?,?)",
                (str(b["id"]), b["title"], b["author"], b["genre"],
                 b["publisher"], b["year"], b["price"]))

conn.commit()
conn.close()
