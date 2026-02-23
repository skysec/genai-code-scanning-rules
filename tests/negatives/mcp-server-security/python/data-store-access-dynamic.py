"""
Negative test cases for WARNING level data store access in MCP tools.
These cases SHOULD NOT be detected by the WARNING level rule.

Tests cover:
- MCP tools with static/hardcoded queries (no dynamic components)
- MCP tools with validated dynamic inputs (allowlists)
- Non-MCP functions with dynamic queries
"""

import sqlite3
from pymongo import MongoClient
import boto3
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

# Mock MCP server setup
class MockServer:
    def tool(self):
        def decorator(func):
            return func
        return decorator

server = MockServer()


# ============================================================================
# Non-MCP Dynamic Queries - Should NOT be flagged
# ============================================================================

# ok: mcp-data-store-access-dynamic
def list_users_sorted_non_mcp(sort_field: str):
    """Regular function with dynamic query - NOT an MCP tool"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    query = f"SELECT * FROM users ORDER BY {sort_field}"
    results = cursor.execute(query).fetchall()
    return results


# ok: mcp-data-store-access-dynamic
def query_dynamic_non_mcp(table: str, condition: str):
    """Regular function with dynamic query - NOT an MCP tool"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    query = f"SELECT * FROM {table} WHERE {condition}"
    results = cursor.execute(query).fetchall()
    return results


# ============================================================================
# MCP Tools with Static Queries - Should NOT be flagged
# ============================================================================

# ok: mcp-data-store-access-dynamic
@server.tool()
def list_users():
    """MCP tool with hardcoded query - NO dynamic components"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    query = "SELECT id, username, email FROM users ORDER BY created_at DESC"
    results = cursor.execute(query).fetchall()
    return results


# ok: mcp-data-store-access-dynamic
@server.tool()
def get_active_users():
    """MCP tool with hardcoded WHERE clause - NO dynamic components"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE status = 'active' ORDER BY username"
    results = cursor.execute(query).fetchall()
    return results


# ok: mcp-data-store-access-dynamic
@server.tool()
def get_user_by_id(user_id: int):
    """MCP tool with parameterized query - NO dynamic SQL construction"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE id = ?"
    result = cursor.execute(query, (user_id,)).fetchone()
    return result


# ok: mcp-data-store-access-dynamic
@server.tool()
def search_users_by_email(email: str):
    """MCP tool with parameterized query - NO dynamic SQL construction"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE email LIKE ?"
    results = cursor.execute(query, (f"%{email}%",)).fetchall()
    return results


# ok: mcp-data-store-access-dynamic
@server.tool()
def get_recent_orders(limit: int = 10):
    """MCP tool with parameterized LIMIT - Uses ? placeholder"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    query = "SELECT * FROM orders ORDER BY created_at DESC LIMIT ?"
    results = cursor.execute(query, (limit,)).fetchall()
    return results


# ============================================================================
# MCP Tools with Validated Dynamic Inputs - Should NOT be flagged
# ============================================================================

# ok: mcp-data-store-access-dynamic
@server.tool()
def list_users_sorted_validated(sort_field: str):
    """MCP tool with validated sort field - Uses allowlist"""
    # Validation with allowlist
    allowed_sort_fields = ['username', 'email', 'created_at', 'updated_at']
    if sort_field not in allowed_sort_fields:
        return {"error": "Invalid sort field"}

    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    # Safe to use after validation
    query = f"SELECT * FROM users ORDER BY {sort_field}"
    results = cursor.execute(query).fetchall()
    return results


# ok: mcp-data-store-access-dynamic
@server.tool()
def query_validated_table(table_name: str, user_id: int):
    """MCP tool with validated table name - Uses allowlist"""
    # Table name validation
    allowed_tables = ['users', 'user_preferences', 'user_sessions']
    if table_name not in allowed_tables:
        return {"error": "Unauthorized table access"}

    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    query = f"SELECT * FROM {table_name} WHERE user_id = ?"
    results = cursor.execute(query, (user_id,)).fetchall()
    return results


# ok: mcp-data-store-access-dynamic
@server.tool()
def get_user_fields_validated(user_id: int, fields: str):
    """MCP tool with validated field selection"""
    # Field validation
    allowed_fields = ['id', 'username', 'email', 'created_at']
    requested_fields = [f.strip() for f in fields.split(',')]

    for field in requested_fields:
        if field not in allowed_fields:
            return {"error": f"Invalid field: {field}"}

    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    # Safe after validation
    query = f"SELECT {fields} FROM users WHERE id = ?"
    result = cursor.execute(query, (user_id,)).fetchone()
    return result


# ============================================================================
# MongoDB Static Queries - Should NOT be flagged
# ============================================================================

# ok: mcp-data-store-access-dynamic
@server.tool()
def list_mongodb_users():
    """MCP tool with static MongoDB query"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db['users']
    results = list(collection.find({'status': 'active'}).sort('username', 1))
    return results


# ok: mcp-data-store-access-dynamic
@server.tool()
def find_user_by_id_mongodb(user_id: str):
    """MCP tool with static MongoDB query"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db['users']
    result = collection.find_one({'_id': user_id})
    return result


# ok: mcp-data-store-access-dynamic
@server.tool()
def count_active_users_mongodb():
    """MCP tool with static MongoDB count"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db['users']
    count = collection.count_documents({'status': 'active'})
    return count


# ============================================================================
# MongoDB Validated Queries - Should NOT be flagged
# ============================================================================

# ok: mcp-data-store-access-dynamic
@server.tool()
def list_mongodb_sorted_validated(sort_field: str):
    """MCP tool with validated MongoDB sort field"""
    allowed_sort = ['username', 'email', 'created_at']
    if sort_field not in allowed_sort:
        return {"error": "Invalid sort field"}

    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db['users']
    results = list(collection.find().sort(sort_field, 1))
    return results


# ok: mcp-data-store-access-dynamic
@server.tool()
def query_mongodb_validated(collection_name: str):
    """MCP tool with validated collection name"""
    allowed_collections = ['users', 'products', 'orders']
    if collection_name not in allowed_collections:
        return {"error": "Unauthorized collection"}

    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db[collection_name]
    results = list(collection.find().limit(10))
    return results


# ============================================================================
# S3 Static Keys - Should NOT be flagged
# ============================================================================

# ok: mcp-data-store-access-dynamic
@server.tool()
def get_config_from_s3(bucket: str):
    """MCP tool with hardcoded S3 key"""
    s3 = boto3.client('s3')
    response = s3.get_object(Bucket=bucket, Key='config/app-config.json')
    return response['Body'].read()


# ok: mcp-data-store-access-dynamic
@server.tool()
def list_user_uploads(bucket: str, user_id: int):
    """MCP tool with parameterized prefix (not f-string)"""
    s3 = boto3.client('s3')
    prefix = f"uploads/user-{user_id}/"  # Constructed but not from dynamic input
    response = s3.list_objects_v2(Bucket=bucket, Prefix=prefix)
    return response.get('Contents', [])


# ============================================================================
# S3 Validated Patterns - Should NOT be flagged
# ============================================================================

# ok: mcp-data-store-access-dynamic
@server.tool()
def get_s3_validated(bucket: str, file_type: str, file_id: str):
    """MCP tool with validated S3 file type"""
    allowed_types = ['images', 'documents', 'videos']
    if file_type not in allowed_types:
        return {"error": "Invalid file type"}

    s3 = boto3.client('s3')
    # Safe after validation
    key = f"{file_type}/{file_id}"
    response = s3.get_object(Bucket=bucket, Key=key)
    return response['Body'].read()


# ============================================================================
# MCP Tools without Database Access - Should NOT be flagged
# ============================================================================

# ok: mcp-data-store-access-dynamic
@server.tool()
def calculate_total(items: list):
    """MCP tool without database access"""
    total = sum(item['price'] for item in items)
    return total


# ok: mcp-data-store-access-dynamic
@server.tool()
def format_user_data(user_dict: dict):
    """MCP tool with dict manipulation only"""
    return {
        'name': user_dict.get('username', ''),
        'email': user_dict.get('email', ''),
        'joined': user_dict.get('created_at', '')
    }


# ok: mcp-data-store-access-dynamic
@server.tool()
def validate_input(data: str, pattern: str):
    """MCP tool with validation logic only"""
    import re
    return bool(re.match(pattern, data))


# ============================================================================
# Hardcoded Dynamic-Looking Queries (but not actually dynamic) - Should NOT be flagged
# ============================================================================

# ok: mcp-data-store-access-dynamic
@server.tool()
def get_dashboard_data():
    """MCP tool with multiple hardcoded queries"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()

    # All queries are hardcoded, no dynamic components
    users = cursor.execute("SELECT COUNT(*) FROM users").fetchone()
    orders = cursor.execute("SELECT COUNT(*) FROM orders").fetchone()
    revenue = cursor.execute("SELECT SUM(amount) FROM transactions").fetchone()

    return {
        'total_users': users[0],
        'total_orders': orders[0],
        'total_revenue': revenue[0]
    }


# ok: mcp-data-store-access-dynamic
@server.tool()
def get_user_with_related_data(user_id: int):
    """MCP tool with parameterized queries - No dynamic SQL"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()

    user = cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    orders = cursor.execute("SELECT * FROM orders WHERE user_id = ?", (user_id,)).fetchall()
    prefs = cursor.execute("SELECT * FROM user_preferences WHERE user_id = ?", (user_id,)).fetchall()

    return {
        'user': user,
        'orders': orders,
        'preferences': prefs
    }
