"""
Positive test cases for INFO level data store access in MCP tools.
These cases SHOULD be detected by the rule.

Tests cover:
- Any SQL database access (read-only included)
- Any NoSQL database access
- Any object store access
- Any data warehouse access
- ORM queries
"""

import sqlite3
import psycopg2
from pymongo import MongoClient
import boto3
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import redis

# Mock MCP server setup
class MockServer:
    def tool(self):
        def decorator(func):
            return func
        return decorator

server = MockServer()


# ============================================================================
# SQL READ Operations - INFO
# ============================================================================

# ruleid: mcp-data-store-access-basic
@server.tool()
def get_user_by_id(user_id: int):
    """MCP tool with SQL SELECT - INFO"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    result = cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    return result


# ruleid: mcp-data-store-access-basic
@server.tool()
def list_all_users():
    """MCP tool with SQL SELECT - INFO"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    results = cursor.execute("SELECT id, username, email FROM users").fetchall()
    return results


# ruleid: mcp-data-store-access-basic
@server.tool()
def search_users(search_term: str):
    """MCP tool with SQL LIKE query - INFO"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username LIKE ?"
    results = cursor.execute(query, (f"%{search_term}%",)).fetchall()
    return results


# ruleid: mcp-data-store-access-basic
@server.tool()
def count_active_users():
    """MCP tool with COUNT query - INFO"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    result = cursor.execute("SELECT COUNT(*) FROM users WHERE status = 'active'").fetchone()
    return result[0]


# ============================================================================
# PostgreSQL Operations - INFO
# ============================================================================

# ruleid: mcp-data-store-access-basic
@server.tool()
def get_postgres_user(user_id: int):
    """MCP tool with PostgreSQL query - INFO"""
    conn = psycopg2.connect("dbname=test user=postgres")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
    result = cursor.fetchone()
    return result


# ============================================================================
# MongoDB READ Operations - INFO
# ============================================================================

# ruleid: mcp-data-store-access-basic
@server.tool()
def find_mongodb_user(user_id: str):
    """MCP tool with MongoDB find_one - INFO"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db['users']
    result = collection.find_one({'_id': user_id})
    return result


# ruleid: mcp-data-store-access-basic
@server.tool()
def list_mongodb_users(limit: int = 10):
    """MCP tool with MongoDB find - INFO"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db['users']
    results = list(collection.find().limit(limit))
    return results


# ruleid: mcp-data-store-access-basic
@server.tool()
def count_mongodb_documents(status: str):
    """MCP tool with MongoDB count - INFO"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db['orders']
    count = collection.count_documents({'status': status})
    return count


# ruleid: mcp-data-store-access-basic
@server.tool()
def aggregate_mongodb_sales():
    """MCP tool with MongoDB aggregation - INFO"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db['sales']
    pipeline = [
        {"$group": {"_id": "$product", "total": {"$sum": "$amount"}}}
    ]
    results = list(collection.aggregate(pipeline))
    return results


# ============================================================================
# S3 READ Operations - INFO
# ============================================================================

# ruleid: mcp-data-store-access-basic
@server.tool()
def get_s3_object(bucket: str, key: str):
    """MCP tool with S3 get_object - INFO"""
    s3 = boto3.client('s3')
    response = s3.get_object(Bucket=bucket, Key=key)
    return response['Body'].read()


# ruleid: mcp-data-store-access-basic
@server.tool()
def list_s3_objects(bucket: str, prefix: str = ""):
    """MCP tool with S3 list - INFO"""
    s3 = boto3.client('s3')
    response = s3.list_objects_v2(Bucket=bucket, Prefix=prefix)
    return response.get('Contents', [])


# ruleid: mcp-data-store-access-basic
@server.tool()
def get_s3_metadata(bucket: str, key: str):
    """MCP tool with S3 head_object - INFO"""
    s3 = boto3.client('s3')
    response = s3.head_object(Bucket=bucket, Key=key)
    return response['Metadata']


# ruleid: mcp-data-store-access-basic
@server.tool()
def download_from_s3(bucket: str, key: str, file_path: str):
    """MCP tool with S3 download - INFO"""
    s3 = boto3.client('s3')
    s3.download_file(bucket, key, file_path)
    return f"Downloaded {key}"


# ============================================================================
# Redis Operations - INFO
# ============================================================================

# ruleid: mcp-data-store-access-basic
@server.tool()
def get_redis_value(key: str):
    """MCP tool with Redis GET - INFO"""
    r = redis.Redis(host='localhost', port=6379, db=0)
    value = r.get(key)
    return value


# ruleid: mcp-data-store-access-basic
@server.tool()
def get_redis_hash(hash_key: str, field: str):
    """MCP tool with Redis HGET - INFO"""
    r = redis.Redis(host='localhost', port=6379, db=0)
    value = r.hget(hash_key, field)
    return value


# ruleid: mcp-data-store-access-basic
@server.tool()
def list_redis_keys(pattern: str):
    """MCP tool with Redis KEYS - INFO"""
    r = redis.Redis(host='localhost', port=6379, db=0)
    keys = r.keys(pattern)
    return keys


# ============================================================================
# SQLAlchemy ORM - INFO
# ============================================================================

# ruleid: mcp-data-store-access-basic
@server.tool()
def query_users_sqlalchemy():
    """MCP tool with SQLAlchemy query - INFO"""
    engine = create_engine('sqlite:///app.db')
    Session = sessionmaker(bind=engine)
    session = Session()
    from sqlalchemy import text
    result = session.execute(text("SELECT * FROM users"))
    return result.fetchall()


# ============================================================================
# Write Operations (should also be caught by ERROR level) - INFO
# ============================================================================

# ruleid: mcp-data-store-access-basic
@server.tool()
def delete_user(user_id: str):
    """MCP tool with DELETE - INFO (also ERROR level)"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()
    return "User deleted"


# ruleid: mcp-data-store-access-basic
@server.tool()
def update_user_role(user_id: str, new_role: str):
    """MCP tool with UPDATE - INFO (also ERROR level)"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET role = ? WHERE id = ?", (new_role, user_id))
    conn.commit()
    return "Role updated"


# ruleid: mcp-data-store-access-basic
@server.tool()
def create_user(username: str, email: str):
    """MCP tool with INSERT - INFO (also ERROR level)"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (username, email) VALUES (?, ?)", (username, email))
    conn.commit()
    return "User created"


# ============================================================================
# Mixed Database Operations - INFO
# ============================================================================

# ruleid: mcp-data-store-access-basic
@server.tool()
def get_user_dashboard(user_id: int):
    """MCP tool with multiple queries - INFO"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()

    user = cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    orders = cursor.execute("SELECT * FROM orders WHERE user_id = ?", (user_id,)).fetchall()
    total = cursor.execute("SELECT SUM(amount) FROM transactions WHERE user_id = ?", (user_id,)).fetchone()

    return {
        'user': user,
        'orders': orders,
        'total_spent': total[0]
    }


# ruleid: mcp-data-store-access-basic
@server.tool()
def cross_database_query(user_id: int):
    """MCP tool accessing multiple databases - INFO"""
    # SQL database
    sql_conn = sqlite3.connect('app.db')
    user = sql_conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()

    # MongoDB
    mongo_client = MongoClient('mongodb://localhost:27017/')
    db = mongo_client['app_db']
    logs = list(db['logs'].find({'user_id': user_id}).limit(10))

    # Redis
    r = redis.Redis()
    session_data = r.get(f"session:{user_id}")

    return {
        'user': user,
        'logs': logs,
        'session': session_data
    }
