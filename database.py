import sqlite3

def get_connection():
    conn = sqlite3.connect('repositories_records.db')
    conn.execute('PRAGMA foreign_keys = ON')
    return conn

def create_repositories_table():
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
    
def create_clone_attempts_table():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
                   CREATE TABLE IF NOT EXISTS clone_attempts(
                   attempt_id TEXT PRIMARY KEY,
                   repo_id TEXT NOT NULL,
                   timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                   status TEXT NOT NULL,
                   error_message TEXT,
                   FOREIGN KEY (repo_id) REFERENCES repositories(repo_id))
                   ''')
    
    conn.commit()
    conn.close()
    
def insert_clone_attempt(attempt_id, repo_id, status, error_message=None):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''INSERT INTO clone_attempts (attempt_id, repo_id, status, error_message) 
                      VALUES (?, ?, ?, ?)''', (attempt_id, repo_id, status, error_message))
    conn.commit()
    conn.close()
    return attempt_id  # Return the attempt_id for reference
    
def update_clone_attempt(attempt_id, new_status, error_message=None):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''UPDATE clone_attempts SET status = ?, error_message = ? WHERE attempt_id = ?''', (new_status, error_message, attempt_id))
    conn.commit()
    conn.close()
    
def get_repo_record(canonical_url):
    
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''SELECT * FROM repositories WHERE canonical_url = ?''', (canonical_url,))
    result = cursor.fetchone()
    conn.close()
    return result

def get_repo_record_by_repo_id(repo_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''SELECT * FROM repositories WHERE repo_id = ?''',(repo_id,))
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
    

def check_clone_attempts(repo_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM clone_attempts WHERE repo_id = ?",
        (repo_id,)
    )

    result = cursor.fetchall()
    conn.close()

    return result

def get_clone_attempts_by_repo_id(repo_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        '''SELECT * FROM clone_attempts
           WHERE repo_id = ?
           ORDER BY timestamp DESC''',
        (repo_id,)
    )

    result = cursor.fetchall()
    conn.close()

    return result

def create_repository_files_metadata_table():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
                   CREATE TABLE IF NOT EXISTS repository_files_metadata(
                   repo_id TEXT NOT NULL,
                   relative_path TEXT NOT NULL,
                   file_format TEXT NOT NULL,
                   category TEXT NOT NULL,
                   PRIMARY KEY (repo_id, relative_path),
                   FOREIGN KEY (repo_id) REFERENCES repositories(repo_id))
                   ''')
    
    conn.commit()
    conn.close()
    
    
def insert_file_metadata(repo_id, relative_path, file_format, category):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''INSERT INTO repository_files_metadata (repo_id, relative_path, file_format, category) 
                      VALUES (?, ?, ?, ?)''', (repo_id, relative_path, file_format, category))
    conn.commit()
    conn.close()
    
def get_file_metadata_by_repo_id(repo_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''SELECT relative_path, file_format, category FROM repository_files_metadata WHERE repo_id = ?''', (repo_id,))
    result = cursor.fetchall()
    conn.close()
    return result