import sqlite3

def init_db():
    conn = sqlite3.connect("codesentry.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            scan_path TEXT,
            files_scanned INTEGER,
            vulnerabilities INTEGER,
            secrets INTEGER,
            config_issues INTEGER,
            scan_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

def save_scan(path, files, vulnerabilities, secrets, config):
    conn = sqlite3.connect("codesentry.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO scans
        (scan_path, files_scanned, vulnerabilities, secrets, config_issues)
        VALUES (?, ?, ?, ?, ?)
    """, (path, files, vulnerabilities, secrets, config))

    conn.commit()
    conn.close()

def get_history():
    conn = sqlite3.connect("codesentry.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM scans ORDER BY id DESC")
    records = cursor.fetchall()

    conn.close()
    return records
