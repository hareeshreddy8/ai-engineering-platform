import sqlite3
from unittest import result

def get_connection():
    conn = sqlite3.connect('repositories_records.db')
    return conn

def create_table():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
                   CREATE TABLE IF NOT EXISTS repositories( 
                   repo_id TEXT PRIMARY KEY,
                   canonical_url TEXT NOT NULL UNIQUE,
                   status TEXT NOT NULL,
                   storage_path TEXT NOT NULL)
                   ''')
    
    conn.commit()
    conn.close()
    
def get_repo_record(canonical_url):
    
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''SELECT * FROM repositories WHERE canonical_url = ?''', (canonical_url,))
    result = cursor.fetchone()
    conn.close()
    return result

def enter_repo_record(repo_id, canonical_url, status, storage_path):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''INSERT INTO repositories (repo_id, canonical_url, status, storage_path) 
                      VALUES (?, ?, ?, ?)''', (repo_id, canonical_url, status, storage_path))
    conn.commit()
    conn.close()
    
def update_repo_status(repo_id, new_status):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''UPDATE repositories SET status = ? WHERE repo_id = ?''', (new_status, repo_id))
    conn.commit()
    conn.close()
    
def check_record():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''SELECT * FROM repositories''')    
    result = cursor.fetchall()
    print(result)
    conn.close()
    

