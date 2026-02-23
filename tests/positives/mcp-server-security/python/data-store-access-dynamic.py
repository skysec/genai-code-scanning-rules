"""
Positive test cases for WARNING level data store access in MCP tools.
These cases SHOULD be detected by the rule.

Tests cover:
- Dynamic SQL queries with user/LLM input (ORDER BY, WHERE clauses)
- Dynamic collection/table access for read operations
- Parameterized queries with dynamic field names
- Unbounded read access patterns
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
# Dynamic SQL ORDER BY - WARNING
# ============================================================================

# ruleid: mcp-data-store-access-dynamic
@server.tool()
def list_users_sorted(sort_field: str):
    """MCP tool with dynamic ORDER BY - WARNING"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    # Dynamic sort field from LLM/user input
    query = f"SELECT * FROM users ORDER BY {sort_field}"
    results = cursor.execute(query).fetchall()
    return results


# ruleid: mcp-data-store-access-dynamic
@server.tool()
def get_products_sorted(sort_by: str, direction: str):
    """MCP tool with dynamic ORDER BY and direction - WARNING"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    query = f"SELECT * FROM products ORDER BY {sort_by} {direction}"
    results = cursor.execute(query).fetchall()
    return results


# ============================================================================
# Dynamic SQL WHERE Clauses - WARNING
# ============================================================================

# ruleid: mcp-data-store-access-dynamic
@server.tool()
def search_users_dynamic(filter_field: str, filter_value: str):
    """MCP tool with dynamic WHERE clause - WARNING"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE {filter_field} = '{filter_value}'"
    results = cursor.execute(query).fetchall()
    return results


# ruleid: mcp-data-store-access-dynamic
@server.tool()
def query_with_condition(table: str, condition: str):
    """MCP tool with dynamic WHERE clause - WARNING"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    query = f"SELECT * FROM {table} WHERE {condition}"
    results = cursor.execute(query).fetchall()
    return results


# ============================================================================
# Dynamic SQL Column Selection - WARNING
# ============================================================================

# ruleid: mcp-data-store-access-dynamic
@server.tool()
def get_user_fields(user_id: int, fields: str):
    """MCP tool with dynamic column selection - WARNING"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    query = f"SELECT {fields} FROM users WHERE id = ?"
    results = cursor.execute(query, (user_id,)).fetchone()
    return results


# ruleid: mcp-data-store-access-dynamic
@server.tool()
def select_dynamic_columns(columns: str, table: str):
    """MCP tool with dynamic columns and table - WARNING"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    query = f"SELECT {columns} FROM {table}"
    results = cursor.execute(query).fetchall()
    return results


# ============================================================================
# Dynamic SQL JOINs - WARNING
# ============================================================================

# ruleid: mcp-data-store-access-dynamic
@server.tool()
def join_tables(join_table: str, join_condition: str):
    """MCP tool with dynamic JOIN - WARNING"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    query = f"SELECT * FROM users JOIN {join_table} ON {join_condition}"
    results = cursor.execute(query).fetchall()
    return results


# ============================================================================
# Dynamic SQL LIMIT/OFFSET - WARNING
# ============================================================================

# ruleid: mcp-data-store-access-dynamic
@server.tool()
def paginate_results(page_size: int, offset: int):
    """MCP tool with dynamic LIMIT/OFFSET - WARNING"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    query = f"SELECT * FROM users LIMIT {page_size} OFFSET {offset}"
    results = cursor.execute(query).fetchall()
    return results


# ============================================================================
# MongoDB Dynamic Sorting - WARNING
# ============================================================================

# ruleid: mcp-data-store-access-dynamic
@server.tool()
def list_mongodb_sorted(sort_field: str, direction: int):
    """MCP tool with dynamic MongoDB sort - WARNING"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db['users']
    results = list(collection.find().sort(sort_field, direction))
    return results


# ruleid: mcp-data-store-access-dynamic
@server.tool()
def sort_documents(collection_name: str, sort_by: str):
    """MCP tool with dynamic collection and sort - WARNING"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db[collection_name]
    results = list(collection.find().sort(sort_by, 1))
    return results


# ============================================================================
# MongoDB Dynamic Queries - WARNING
# ============================================================================

# ruleid: mcp-data-store-access-dynamic
@server.tool()
def find_by_field(field_name: str, field_value: str):
    """MCP tool with dynamic MongoDB query field - WARNING"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db['users']
    query = {field_name: field_value}
    results = list(collection.find(query))
    return results


# ruleid: mcp-data-store-access-dynamic
@server.tool()
def query_mongodb_dynamic(collection_name: str, query_dict: dict):
    """MCP tool with dynamic collection and query - WARNING"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db[collection_name]
    results = list(collection.find(query_dict))
    return results


# ============================================================================
# MongoDB Dynamic Aggregation - WARNING
# ============================================================================

# ruleid: mcp-data-store-access-dynamic
@server.tool()
def aggregate_by_field(group_field: str):
    """MCP tool with dynamic aggregation field - WARNING"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db['sales']
    pipeline = [
        {"$group": {"_id": f"${group_field}", "total": {"$sum": "$amount"}}}
    ]
    results = list(collection.aggregate(pipeline))
    return results


# ruleid: mcp-data-store-access-dynamic
@server.tool()
def custom_aggregation(pipeline: list):
    """MCP tool with user-provided pipeline - WARNING"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db['analytics']
    results = list(collection.aggregate(pipeline))
    return results


# ============================================================================
# S3 Dynamic Key Patterns - WARNING
# ============================================================================

# ruleid: mcp-data-store-access-dynamic
@server.tool()
def list_s3_keys(bucket: str, prefix_pattern: str):
    """MCP tool with dynamic S3 prefix - WARNING"""
    s3 = boto3.client('s3')
    # Prefix comes from LLM/user input
    response = s3.list_objects_v2(Bucket=bucket, Prefix=prefix_pattern)
    return response.get('Contents', [])


# ruleid: mcp-data-store-access-dynamic
@server.tool()
def get_s3_by_pattern(bucket: str, key_pattern: str):
    """MCP tool with dynamic S3 key pattern - WARNING"""
    s3 = boto3.client('s3')
    # Key pattern from LLM/user input
    response = s3.get_object(Bucket=bucket, Key=key_pattern)
    return response['Body'].read()


# ============================================================================
# SQLAlchemy Dynamic Queries - WARNING
# ============================================================================

# ruleid: mcp-data-store-access-dynamic
@server.tool()
def query_with_dynamic_filter(filter_clause: str):
    """MCP tool with dynamic SQLAlchemy filter - WARNING"""
    engine = create_engine('sqlite:///app.db')
    Session = sessionmaker(bind=engine)
    session = Session()
    # Using text() with dynamic filter
    query = session.execute(text(f"SELECT * FROM users WHERE {filter_clause}"))
    return query.fetchall()


# ruleid: mcp-data-store-access-dynamic
@server.tool()
def dynamic_order_sqlalchemy(sort_field: str):
    """MCP tool with dynamic ORDER BY in SQLAlchemy - WARNING"""
    engine = create_engine('sqlite:///app.db')
    Session = sessionmaker(bind=engine)
    session = Session()
    query = session.execute(text(f"SELECT * FROM users ORDER BY {sort_field}"))
    return query.fetchall()


# ============================================================================
# String Formatting in Queries - WARNING
# ============================================================================

# ruleid: mcp-data-store-access-dynamic
@server.tool()
def search_with_format(search_column: str, search_value: str):
    """MCP tool with .format() in query - WARNING"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE {} = ?".format(search_column)
    results = cursor.execute(query, (search_value,)).fetchall()
    return results


# ruleid: mcp-data-store-access-dynamic
@server.tool()
def query_with_percent(table: str, column: str):
    """MCP tool with % formatting in query - WARNING"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    query = "SELECT * FROM %s WHERE %s IS NOT NULL" % (table, column)
    results = cursor.execute(query).fetchall()
    return results


# ============================================================================
# Mixed Dynamic Patterns - WARNING
# ============================================================================

# ruleid: mcp-data-store-access-dynamic
@server.tool()
def advanced_search(table: str, search_fields: list, sort_by: str, limit: int):
    """MCP tool with multiple dynamic components - WARNING"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    fields_str = ', '.join(search_fields)
    query = f"SELECT {fields_str} FROM {table} ORDER BY {sort_by} LIMIT {limit}"
    results = cursor.execute(query).fetchall()
    return results


# ruleid: mcp-data-store-access-dynamic
@server.tool()
def complex_mongodb_query(collection: str, filter_field: str, sort_field: str, limit: int):
    """MCP tool with multiple dynamic MongoDB components - WARNING"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    col = db[collection]
    query = {filter_field: {"$exists": True}}
    results = list(col.find(query).sort(sort_field, -1).limit(limit))
    return results
