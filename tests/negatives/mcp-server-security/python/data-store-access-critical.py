"""
Negative test cases for ERROR level data store access in MCP tools.
These cases SHOULD NOT be detected by the ERROR level rule.

Tests cover:
- Database operations OUTSIDE of MCP tools (regular application code)
- MCP tools without database access
- Read-only database operations (should be INFO/WARNING, not ERROR)
- MCP tools with non-database operations
"""

import sqlite3
from pymongo import MongoClient
import boto3
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Mock MCP server setup
class MockServer:
    def tool(self):
        def decorator(func):
            return func
        return decorator

server = MockServer()


# ============================================================================
# Non-MCP Database Operations - Should NOT be flagged
# ============================================================================

# ok: mcp-data-store-access-critical
def delete_user_non_mcp(user_id: str):
    """Regular function with DELETE - NOT an MCP tool"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()
    return "User deleted"


# ok: mcp-data-store-access-critical
def update_user_role_non_mcp(user_id: str, new_role: str):
    """Regular function with UPDATE - NOT an MCP tool"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET role = ? WHERE id = ?", (new_role, user_id))
    conn.commit()
    return "User role updated"


# ok: mcp-data-store-access-critical
def insert_user_non_mcp(username: str, password: str):
    """Regular function with INSERT - NOT an MCP tool"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)",
                   (username, password))
    conn.commit()
    return "User created"


# ok: mcp-data-store-access-critical
class UserRepository:
    """Repository pattern - NOT an MCP tool"""

    def delete_user(self, user_id: int):
        conn = sqlite3.connect('app.db')
        cursor = conn.cursor()
        cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
        conn.commit()

    def update_user(self, user_id: int, data: dict):
        conn = sqlite3.connect('app.db')
        cursor = conn.cursor()
        cursor.execute("UPDATE users SET email = ? WHERE id = ?",
                      (data['email'], user_id))
        conn.commit()


# ============================================================================
# MCP Tools WITHOUT Database Access - Should NOT be flagged
# ============================================================================

# ok: mcp-data-store-access-critical
@server.tool()
def calculate_sum(a: int, b: int):
    """MCP tool without database access"""
    return a + b


# ok: mcp-data-store-access-critical
@server.tool()
def format_text(text: str, uppercase: bool = False):
    """MCP tool with string manipulation only"""
    return text.upper() if uppercase else text.lower()


# ok: mcp-data-store-access-critical
@server.tool()
def get_current_time():
    """MCP tool returning system info"""
    import datetime
    return datetime.datetime.now().isoformat()


# ok: mcp-data-store-access-critical
@server.tool()
def validate_email(email: str):
    """MCP tool with validation logic only"""
    import re
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email) is not None


# ok: mcp-data-store-access-critical
@server.tool()
def process_json(json_data: dict):
    """MCP tool with JSON processing only"""
    import json
    return json.dumps(json_data, indent=2)


# ============================================================================
# MCP Tools with READ-ONLY Operations - Should NOT be ERROR level
# (These should be caught by INFO or WARNING rules instead)
# ============================================================================

# ok: mcp-data-store-access-critical
@server.tool()
def get_user_by_id(user_id: int):
    """MCP tool with SELECT only - NOT write/delete"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    result = cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    return result


# ok: mcp-data-store-access-critical
@server.tool()
def list_all_users():
    """MCP tool with SELECT only - NOT write/delete"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    results = cursor.execute("SELECT id, username, email FROM users").fetchall()
    return results


# ok: mcp-data-store-access-critical
@server.tool()
def search_users(search_term: str):
    """MCP tool with SELECT only - NOT write/delete"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username LIKE ?"
    results = cursor.execute(query, (f"%{search_term}%",)).fetchall()
    return results


# ok: mcp-data-store-access-critical
@server.tool()
def count_users():
    """MCP tool with COUNT query - NOT write/delete"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    result = cursor.execute("SELECT COUNT(*) FROM users").fetchone()
    return result[0]


# ok: mcp-data-store-access-critical
@server.tool()
def get_user_stats(user_id: int):
    """MCP tool with aggregate query - NOT write/delete"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    result = cursor.execute(
        "SELECT COUNT(*), AVG(amount) FROM transactions WHERE user_id = ?",
        (user_id,)
    ).fetchone()
    return {"count": result[0], "average": result[1]}


# ============================================================================
# MCP Tools with MongoDB READ-ONLY - Should NOT be ERROR level
# ============================================================================

# ok: mcp-data-store-access-critical
@server.tool()
def find_mongodb_user(user_id: str):
    """MCP tool with MongoDB find_one - NOT write/delete"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db['users']
    result = collection.find_one({'_id': user_id})
    return result


# ok: mcp-data-store-access-critical
@server.tool()
def list_mongodb_users(limit: int = 10):
    """MCP tool with MongoDB find - NOT write/delete"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db['users']
    results = list(collection.find().limit(limit))
    return results


# ok: mcp-data-store-access-critical
@server.tool()
def count_mongodb_documents(status: str):
    """MCP tool with MongoDB count_documents - NOT write/delete"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db['orders']
    count = collection.count_documents({'status': status})
    return count


# ok: mcp-data-store-access-critical
@server.tool()
def aggregate_mongodb_data(pipeline: list):
    """MCP tool with MongoDB aggregate - NOT write/delete"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db['sales']
    results = list(collection.aggregate(pipeline))
    return results


# ============================================================================
# MCP Tools with S3 READ-ONLY - Should NOT be ERROR level
# ============================================================================

# ok: mcp-data-store-access-critical
@server.tool()
def get_s3_object(bucket: str, key: str):
    """MCP tool with S3 get_object - NOT write/delete"""
    s3 = boto3.client('s3')
    response = s3.get_object(Bucket=bucket, Key=key)
    return response['Body'].read()


# ok: mcp-data-store-access-critical
@server.tool()
def list_s3_objects(bucket: str, prefix: str = ""):
    """MCP tool with S3 list_objects_v2 - NOT write/delete"""
    s3 = boto3.client('s3')
    response = s3.list_objects_v2(Bucket=bucket, Prefix=prefix)
    return response.get('Contents', [])


# ok: mcp-data-store-access-critical
@server.tool()
def get_s3_metadata(bucket: str, key: str):
    """MCP tool with S3 head_object - NOT write/delete"""
    s3 = boto3.client('s3')
    response = s3.head_object(Bucket=bucket, Key=key)
    return response['Metadata']


# ok: mcp-data-store-access-critical
@server.tool()
def download_from_s3(bucket: str, key: str, file_path: str):
    """MCP tool with S3 download_file - NOT write/delete"""
    s3 = boto3.client('s3')
    s3.download_file(bucket, key, file_path)
    return f"Downloaded {key} to {file_path}"


# ============================================================================
# MCP Tools with File System Operations - Should NOT be flagged
# ============================================================================

# ok: mcp-data-store-access-critical
@server.tool()
def read_local_file(file_path: str):
    """MCP tool with local file read - NOT database access"""
    with open(file_path, 'r') as f:
        return f.read()


# ok: mcp-data-store-access-critical
@server.tool()
def write_local_file(file_path: str, content: str):
    """MCP tool with local file write - NOT database access"""
    with open(file_path, 'w') as f:
        f.write(content)
    return "File written"


# ok: mcp-data-store-access-critical
@server.tool()
def list_directory(dir_path: str):
    """MCP tool with directory listing - NOT database access"""
    import os
    return os.listdir(dir_path)


# ============================================================================
# MCP Tools with API Calls - Should NOT be flagged
# ============================================================================

# ok: mcp-data-store-access-critical
@server.tool()
def fetch_api_data(url: str):
    """MCP tool with HTTP request - NOT database access"""
    import requests
    response = requests.get(url)
    return response.json()


# ok: mcp-data-store-access-critical
@server.tool()
def post_to_api(url: str, data: dict):
    """MCP tool with HTTP POST - NOT database access"""
    import requests
    response = requests.post(url, json=data)
    return response.status_code


# ============================================================================
# Background Jobs / Migrations - Should NOT be flagged
# ============================================================================

# ok: mcp-data-store-access-critical
def run_migration():
    """Database migration - NOT an MCP tool"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    cursor.execute("ALTER TABLE users ADD COLUMN created_at TIMESTAMP")
    cursor.execute("UPDATE users SET created_at = CURRENT_TIMESTAMP")
    conn.commit()


# ok: mcp-data-store-access-critical
def cleanup_old_records():
    """Background cleanup job - NOT an MCP tool"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM sessions WHERE expires_at < datetime('now')")
    conn.commit()


# ok: mcp-data-store-access-critical
class DatabaseSeeder:
    """Database seeding - NOT an MCP tool"""

    def seed_users(self):
        conn = sqlite3.connect('app.db')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (username) VALUES ('admin')")
        conn.commit()
