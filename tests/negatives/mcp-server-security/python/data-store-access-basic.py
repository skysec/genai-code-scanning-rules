"""
Negative test cases for INFO level data store access in MCP tools.
These cases SHOULD NOT be detected by the rule.

Tests cover:
- Non-MCP functions with database access
- MCP tools without database/object store access
"""

import sqlite3
from pymongo import MongoClient
import boto3
import redis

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

# ok: mcp-data-store-access-basic
def get_user_non_mcp(user_id: int):
    """Regular function with database access - NOT an MCP tool"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    result = cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    return result


# ok: mcp-data-store-access-basic
def list_users_non_mcp():
    """Regular function with database access - NOT an MCP tool"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    results = cursor.execute("SELECT * FROM users").fetchall()
    return results


# ok: mcp-data-store-access-basic
class UserRepository:
    """Repository class - NOT an MCP tool"""

    def find_by_id(self, user_id: int):
        conn = sqlite3.connect('app.db')
        cursor = conn.cursor()
        return cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()

    def find_all(self):
        conn = sqlite3.connect('app.db')
        cursor = conn.cursor()
        return cursor.execute("SELECT * FROM users").fetchall()


# ok: mcp-data-store-access-basic
def mongodb_query_non_mcp(user_id: str):
    """Regular function with MongoDB - NOT an MCP tool"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db['users']
    return collection.find_one({'_id': user_id})


# ok: mcp-data-store-access-basic
def s3_fetch_non_mcp(bucket: str, key: str):
    """Regular function with S3 - NOT an MCP tool"""
    s3 = boto3.client('s3')
    response = s3.get_object(Bucket=bucket, Key=key)
    return response['Body'].read()


# ok: mcp-data-store-access-basic
def redis_get_non_mcp(key: str):
    """Regular function with Redis - NOT an MCP tool"""
    r = redis.Redis(host='localhost', port=6379, db=0)
    return r.get(key)


# ============================================================================
# MCP Tools WITHOUT Database Access - Should NOT be flagged
# ============================================================================

# ok: mcp-data-store-access-basic
@server.tool()
def calculate_sum(numbers: list):
    """MCP tool with calculation only - NO database access"""
    return sum(numbers)


# ok: mcp-data-store-access-basic
@server.tool()
def format_text(text: str, uppercase: bool = False):
    """MCP tool with string manipulation - NO database access"""
    return text.upper() if uppercase else text.lower()


# ok: mcp-data-store-access-basic
@server.tool()
def get_current_timestamp():
    """MCP tool returning system info - NO database access"""
    import datetime
    return datetime.datetime.now().isoformat()


# ok: mcp-data-store-access-basic
@server.tool()
def validate_email(email: str):
    """MCP tool with validation logic - NO database access"""
    import re
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email) is not None


# ok: mcp-data-store-access-basic
@server.tool()
def process_json(json_data: dict):
    """MCP tool with JSON processing - NO database access"""
    import json
    return json.dumps(json_data, indent=2)


# ok: mcp-data-store-access-basic
@server.tool()
def sort_list(items: list, reverse: bool = False):
    """MCP tool with list sorting - NO database access"""
    return sorted(items, reverse=reverse)


# ok: mcp-data-store-access-basic
@server.tool()
def filter_list(items: list, predicate: str):
    """MCP tool with list filtering - NO database access"""
    if predicate == 'even':
        return [x for x in items if x % 2 == 0]
    elif predicate == 'odd':
        return [x for x in items if x % 2 != 0]
    return items


# ok: mcp-data-store-access-basic
@server.tool()
def generate_report(data: dict):
    """MCP tool with report generation - NO database access"""
    lines = []
    lines.append("=== Report ===")
    for key, value in data.items():
        lines.append(f"{key}: {value}")
    return "\n".join(lines)


# ok: mcp-data-store-access-basic
@server.tool()
def calculate_statistics(numbers: list):
    """MCP tool with calculations - NO database access"""
    import statistics
    return {
        'mean': statistics.mean(numbers),
        'median': statistics.median(numbers),
        'stdev': statistics.stdev(numbers) if len(numbers) > 1 else 0
    }


# ok: mcp-data-store-access-basic
@server.tool()
def fetch_url(url: str):
    """MCP tool with HTTP request - NO database access"""
    import requests
    response = requests.get(url)
    return response.json()


# ok: mcp-data-store-access-basic
@server.tool()
def read_local_file(file_path: str):
    """MCP tool with file I/O - NO database access"""
    with open(file_path, 'r') as f:
        return f.read()


# ok: mcp-data-store-access-basic
@server.tool()
def write_local_file(file_path: str, content: str):
    """MCP tool with file write - NO database access"""
    with open(file_path, 'w') as f:
        f.write(content)
    return "File written"


# ok: mcp-data-store-access-basic
@server.tool()
def parse_csv(csv_content: str):
    """MCP tool with CSV parsing - NO database access"""
    import csv
    import io
    reader = csv.DictReader(io.StringIO(csv_content))
    return list(reader)


# ok: mcp-data-store-access-basic
@server.tool()
def convert_units(value: float, from_unit: str, to_unit: str):
    """MCP tool with unit conversion - NO database access"""
    conversions = {
        ('celsius', 'fahrenheit'): lambda x: x * 9/5 + 32,
        ('fahrenheit', 'celsius'): lambda x: (x - 32) * 5/9,
        ('km', 'miles'): lambda x: x * 0.621371,
        ('miles', 'km'): lambda x: x / 0.621371,
    }
    key = (from_unit.lower(), to_unit.lower())
    if key in conversions:
        return conversions[key](value)
    return value


# ok: mcp-data-store-access-basic
@server.tool()
def encrypt_text(text: str, key: str):
    """MCP tool with encryption - NO database access"""
    import hashlib
    return hashlib.sha256(f"{text}{key}".encode()).hexdigest()


# ============================================================================
# Background Jobs / Migrations - Should NOT be flagged
# ============================================================================

# ok: mcp-data-store-access-basic
def run_database_migration():
    """Database migration - NOT an MCP tool"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    cursor.execute("ALTER TABLE users ADD COLUMN last_login TIMESTAMP")
    conn.commit()


# ok: mcp-data-store-access-basic
def cleanup_old_sessions():
    """Background job - NOT an MCP tool"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM sessions WHERE expires_at < datetime('now')")
    conn.commit()


# ok: mcp-data-store-access-basic
class DatabaseSeeder:
    """Database seeding - NOT an MCP tool"""

    def seed_data(self):
        conn = sqlite3.connect('app.db')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (username, email) VALUES ('admin', 'admin@example.com')")
        conn.commit()
