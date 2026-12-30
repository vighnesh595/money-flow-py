import sqlite3

con = sqlite3.connect("money.db", check_same_thread=False)
con.row_factory = sqlite3.Row
con.execute("""CREATE TABLE IF NOT EXISTS spends (
    id INTEGER PRIMARY KEY, amount REAL, category TEXT, note TEXT, date TEXT)""")
con.execute("CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value REAL)")


def run(sql, values=()):
    with con:  # saves automatically
        return con.execute(sql, values).fetchall()


def get_income():
    rows = run("SELECT value FROM settings WHERE key = 'income'")
    return rows[0]["value"] if rows else 0.0


def set_income(value):
    run("INSERT OR REPLACE INTO settings VALUES ('income', ?)", (value,))


def all_spends():
    return [dict(r) for r in run("SELECT * FROM spends ORDER BY date DESC, id DESC")]


def add_spend(amount, category, note, date):
    run("INSERT INTO spends (amount, category, note, date) VALUES (?, ?, ?, ?)",
        (amount, category, note, str(date)))


def update_spend(id, amount, category, note, date):
    run("UPDATE spends SET amount = ?, category = ?, note = ?, date = ? WHERE id = ?",
        (amount, category, note, str(date), id))


def delete_spend(id):
    run("DELETE FROM spends WHERE id = ?", (id,))
