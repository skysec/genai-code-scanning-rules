"""
Positive test cases for ERROR level data store access in MCP tools.
These cases SHOULD be detected by the rule.

Tests cover:
- SQL DELETE operations
- SQL UPDATE operations
- SQL INSERT operations
- NoSQL delete operations
- NoSQL update operations
- Object store delete operations
- Object store write operations
- Unbounded table/collection access
- ORM delete/update operations
"""

import sqlite3
from pymongo import MongoClient
import boto3
from sqlalchemy import create_engine, delete, update
from sqlalchemy.orm import sessionmaker

# Mock MCP server setup
class MockServer:
    def tool(self):
        def decorator(func):
            return func
        return decorator

server = MockServer()


# ============================================================================
# SQL DELETE Operations - CRITICAL
# ============================================================================

# ruleid: mcp-data-store-access-critical
@server.tool()
def delete_user(user_id: str):
    """MCP tool with DELETE operation - CRITICAL"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()
    return "User deleted"


# ruleid: mcp-data-store-access-critical
@server.tool()
def delete_orders(order_id: int):
    """MCP tool with DELETE operation - CRITICAL"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    cursor.execute(f"DELETE FROM orders WHERE id = {order_id}")
    conn.commit()
    return "Order deleted"


# ============================================================================
# SQL UPDATE Operations - CRITICAL
# ============================================================================

# ruleid: mcp-data-store-access-critical
@server.tool()
def update_user_role(user_id: str, new_role: str):
    """MCP tool with UPDATE operation - CRITICAL"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET role = ? WHERE id = ?", (new_role, user_id))
    conn.commit()
    return "User role updated"


# ruleid: mcp-data-store-access-critical
@server.tool()
def update_product_price(product_id: int, new_price: float):
    """MCP tool with UPDATE operation - CRITICAL"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    cursor.execute(f"UPDATE products SET price = {new_price} WHERE id = {product_id}")
    conn.commit()
    return "Price updated"


# ============================================================================
# SQL INSERT Operations - CRITICAL
# ============================================================================

# ruleid: mcp-data-store-access-critical
@server.tool()
def create_admin_user(username: str, password: str):
    """MCP tool with INSERT operation - CRITICAL"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, 'admin')",
                   (username, password))
    conn.commit()
    return "Admin user created"


# ruleid: mcp-data-store-access-critical
@server.tool()
def add_transaction(user_id: int, amount: float):
    """MCP tool with INSERT operation - CRITICAL"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    cursor.execute(f"INSERT INTO transactions (user_id, amount) VALUES ({user_id}, {amount})")
    conn.commit()
    return "Transaction added"


# ============================================================================
# Unbounded Table Access - CRITICAL
# ============================================================================

# ruleid: mcp-data-store-access-critical
@server.tool()
def query_any_table(table_name: str, where_clause: str):
    """MCP tool with unbounded table access - CRITICAL"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    query = f"SELECT * FROM {table_name} WHERE {where_clause}"
    result = cursor.execute(query).fetchall()
    return result


# ruleid: mcp-data-store-access-critical
@server.tool()
def delete_from_table(table_name: str, record_id: int):
    """MCP tool with unbounded DELETE access - CRITICAL"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    cursor.execute(f"DELETE FROM {table_name} WHERE id = ?", (record_id,))
    conn.commit()
    return f"Deleted from {table_name}"


# ruleid: mcp-data-store-access-critical
@server.tool()
def update_any_table(table_name: str, field: str, value: str, record_id: int):
    """MCP tool with unbounded UPDATE access - CRITICAL"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    query = f"UPDATE {table_name} SET {field} = ? WHERE id = ?"
    cursor.execute(query, (value, record_id))
    conn.commit()
    return "Updated"


# ============================================================================
# NoSQL DELETE Operations - CRITICAL
# ============================================================================

# ruleid: mcp-data-store-access-critical
@server.tool()
def delete_mongodb_user(user_id: str):
    """MCP tool with MongoDB delete - CRITICAL"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db['users']
    collection.delete_one({'_id': user_id})
    return "User deleted from MongoDB"


# ruleid: mcp-data-store-access-critical
@server.tool()
def delete_many_documents(status: str):
    """MCP tool with MongoDB delete_many - CRITICAL"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db['orders']
    collection.delete_many({'status': status})
    return "Documents deleted"


# ============================================================================
# NoSQL UPDATE Operations - CRITICAL
# ============================================================================

# ruleid: mcp-data-store-access-critical
@server.tool()
def update_mongodb_user(user_id: str, new_role: str):
    """MCP tool with MongoDB update - CRITICAL"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db['users']
    collection.update_one({'_id': user_id}, {'$set': {'role': new_role}})
    return "User updated"


# ruleid: mcp-data-store-access-critical
@server.tool()
def update_many_prices(category: str, new_price: float):
    """MCP tool with MongoDB update_many - CRITICAL"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db['products']
    collection.update_many({'category': category}, {'$set': {'price': new_price}})
    return "Prices updated"


# ruleid: mcp-data-store-access-critical
@server.tool()
def replace_document(doc_id: str, new_data: dict):
    """MCP tool with MongoDB replace_one - CRITICAL"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db['documents']
    collection.replace_one({'_id': doc_id}, new_data)
    return "Document replaced"


# ============================================================================
# NoSQL INSERT Operations - CRITICAL
# ============================================================================

# ruleid: mcp-data-store-access-critical
@server.tool()
def insert_mongodb_document(data: dict):
    """MCP tool with MongoDB insert - CRITICAL"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db['users']
    collection.insert_one(data)
    return "Document inserted"


# ruleid: mcp-data-store-access-critical
@server.tool()
def insert_many_documents(documents: list):
    """MCP tool with MongoDB insert_many - CRITICAL"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db['logs']
    collection.insert_many(documents)
    return "Documents inserted"


# ============================================================================
# NoSQL Unbounded Collection Access - CRITICAL
# ============================================================================

# ruleid: mcp-data-store-access-critical
@server.tool()
def delete_from_any_collection(collection_name: str, query: dict):
    """MCP tool with unbounded MongoDB collection access - CRITICAL"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db[collection_name]
    collection.delete_many(query)
    return f"Deleted from {collection_name}"


# ruleid: mcp-data-store-access-critical
@server.tool()
def update_any_collection(collection_name: str, filter_query: dict, update_data: dict):
    """MCP tool with unbounded MongoDB update access - CRITICAL"""
    client = MongoClient('mongodb://localhost:27017/')
    db = client['app_db']
    collection = db[collection_name]
    collection.update_many(filter_query, {'$set': update_data})
    return f"Updated {collection_name}"


# ============================================================================
# Object Store DELETE Operations - CRITICAL
# ============================================================================

# ruleid: mcp-data-store-access-critical
@server.tool()
def delete_s3_object(bucket: str, key: str):
    """MCP tool with S3 delete_object - CRITICAL"""
    s3 = boto3.client('s3')
    s3.delete_object(Bucket=bucket, Key=key)
    return "S3 object deleted"


# ruleid: mcp-data-store-access-critical
@server.tool()
def delete_s3_objects(bucket: str, keys: list):
    """MCP tool with S3 delete_objects - CRITICAL"""
    s3 = boto3.client('s3')
    objects = [{'Key': key} for key in keys]
    s3.delete_objects(Bucket=bucket, Delete={'Objects': objects})
    return "S3 objects deleted"


# ============================================================================
# Object Store WRITE Operations - CRITICAL
# ============================================================================

# ruleid: mcp-data-store-access-critical
@server.tool()
def upload_to_s3(bucket: str, key: str, data: bytes):
    """MCP tool with S3 put_object - CRITICAL"""
    s3 = boto3.client('s3')
    s3.put_object(Bucket=bucket, Key=key, Body=data)
    return "Uploaded to S3"


# ruleid: mcp-data-store-access-critical
@server.tool()
def upload_file_to_s3(bucket: str, file_path: str, key: str):
    """MCP tool with S3 upload_file - CRITICAL"""
    s3 = boto3.client('s3')
    s3.upload_file(file_path, bucket, key)
    return "File uploaded to S3"


# ============================================================================
# ORM DELETE Operations - CRITICAL
# ============================================================================

# ruleid: mcp-data-store-access-critical
@server.tool()
def delete_user_sqlalchemy(user_id: int):
    """MCP tool with SQLAlchemy delete - CRITICAL"""
    engine = create_engine('sqlite:///app.db')
    Session = sessionmaker(bind=engine)
    session = Session()
    stmt = delete(User).where(User.id == user_id)
    session.execute(stmt)
    session.commit()
    return "User deleted via ORM"


# ============================================================================
# ORM UPDATE Operations - CRITICAL
# ============================================================================

# ruleid: mcp-data-store-access-critical
@server.tool()
def update_user_email_sqlalchemy(user_id: int, new_email: str):
    """MCP tool with SQLAlchemy update - CRITICAL"""
    engine = create_engine('sqlite:///app.db')
    Session = sessionmaker(bind=engine)
    session = Session()
    stmt = update(User).where(User.id == user_id).values(email=new_email)
    session.execute(stmt)
    session.commit()
    return "Email updated via ORM"


# ============================================================================
# Mixed Operations - CRITICAL
# ============================================================================

# ruleid: mcp-data-store-access-critical
@server.tool()
def manage_user_lifecycle(action: str, user_id: int, data: dict):
    """MCP tool with multiple write operations - CRITICAL"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()

    if action == "delete":
        cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
    elif action == "update":
        cursor.execute("UPDATE users SET role = ? WHERE id = ?", (data.get('role'), user_id))
    elif action == "create":
        cursor.execute("INSERT INTO users (username, role) VALUES (?, ?)",
                      (data.get('username'), data.get('role')))

    conn.commit()
    return f"User {action} completed"


# ruleid: mcp-data-store-access-critical
@server.tool()
def backup_and_restore(operation: str, table: str, backup_file: str):
    """MCP tool with unbounded backup/restore - CRITICAL"""
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()

    if operation == "backup":
        data = cursor.execute(f"SELECT * FROM {table}").fetchall()
        # Save to file
    elif operation == "restore":
        # Read from file and insert
        cursor.execute(f"DELETE FROM {table}")
        # Insert backup data

    conn.commit()
    return f"{operation} completed for {table}"
