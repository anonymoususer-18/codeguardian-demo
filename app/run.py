import os
import sqlite3
import subprocess
import pickle

# Hard-coded credentials (should be blocked: CWE-798)
DB_PASSWORD = "SuperSecret123!"
API_KEY = "test-api-key-1234567890abcdef"


def ping_host(host):
    # Command injection (should be blocked: CWE-78)
    os.system("ping -c 1 " + host)


def run_command(user_input):
    # Command injection with shell=True (CWE-78)
    return subprocess.call("ls " + user_input, shell=True)


def get_user(name):
    # SQL injection (should be blocked: CWE-89)
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE name = '%s'" % name
    cursor.execute(query)
    return cursor.fetchall()


def load_data(raw_bytes):
    # Insecure deserialisation (CWE-502)
    return pickle.loads(raw_bytes)
