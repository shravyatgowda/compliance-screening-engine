import asyncio, csv, json, os, sqlite3, urllib.parse, urllib.request

VENDOR = os.getenv("VENDOR_URL", "http://localhost:4000")

def call(name):
    url = f"{VENDOR}/check?name={urllib.parse.quote(name)}"
    with urllib.request.urlopen(url, timeout=3) as r:
        return json.load(r)

async def check(name, tries=3):
    for n in range(tries):
        try:
            res = await asyncio.to_thread(call, name)
            return ("flagged" if res["match"] else "clear"), n + 1
        except OSError:
            await asyncio.sleep(0.2 * 2**n)
    return "manual_review", tries

def dedupe(rows):
    return list({(r["name"].strip().lower(), r["country"]): r for r in rows}.values())

def connect():
    dsn = os.getenv("DATABASE_URL")
    if dsn:
        import psycopg
        return psycopg.connect(dsn), "%s"
    return sqlite3.connect("audit.db"), "?"

async def main():
    with open("data/entities.csv") as f:
        rows = dedupe(list(csv.DictReader(f)))
    results = await asyncio.gather(*(check(r["name"].strip()) for r in rows))
    audit = [(r["name"].strip(), r["country"], s, a) for r, (s, a) in zip(rows, results)]
    db, p = connect()
    cur = db.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS audit(name TEXT, country TEXT, status TEXT, attempts INT, at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)")
    cur.executemany(f"INSERT INTO audit(name,country,status,attempts) VALUES({p},{p},{p},{p})", audit)
    db.commit()
    db.close()
    with open("output/results.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["name", "country", "status", "attempts"])
        w.writerows(audit)

if __name__ == "__main__":
    asyncio.run(main())
