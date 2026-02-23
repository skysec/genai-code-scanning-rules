/*
Negative test cases for WARNING level data store access in MCP tools.
These cases SHOULD NOT be detected by the WARNING level rule.

Tests cover:
- Static/hardcoded queries (no dynamic components)
- Validated dynamic inputs (allowlists)
*/

import { Client } from 'pg';
import { Collection } from 'mongodb';
import * as mongodb from 'mongodb';

// ============================================================================
// Static SQL Queries - Should NOT be flagged
// ============================================================================

// ok: mcp-data-store-access-dynamic
async function listUsers(client: Client): Promise<any[]> {
  // MCP tool with hardcoded query - NO dynamic components
  const result = await client.query('SELECT id, username, email FROM users ORDER BY created_at DESC');
  return result.rows;
}

// ok: mcp-data-store-access-dynamic
async function getActiveUsers(client: Client): Promise<any[]> {
  // MCP tool with hardcoded WHERE clause - NO dynamic components
  const result = await client.query("SELECT * FROM users WHERE status = 'active' ORDER BY username");
  return result.rows;
}

// ok: mcp-data-store-access-dynamic
async function getUserByID(client: Client, userId: string): Promise<any> {
  // MCP tool with parameterized query - NO dynamic SQL construction
  const result = await client.query('SELECT * FROM users WHERE id = $1', [userId]);
  return result.rows[0];
}

// ok: mcp-data-store-access-dynamic
async function searchUsersByEmail(client: Client, email: string): Promise<any[]> {
  // MCP tool with parameterized query - NO dynamic SQL construction
  const result = await client.query('SELECT * FROM users WHERE email LIKE $1', [`%${email}%`]);
  return result.rows;
}

// ============================================================================
// Validated Dynamic Inputs - Should NOT be flagged
// ============================================================================

const ALLOWED_SORT_FIELDS = ['username', 'email', 'created_at', 'updated_at'];

// ok: mcp-data-store-access-dynamic
async function listUsersSortedValidated(client: Client, sortField: string): Promise<any[]> {
  // MCP tool with validated sort field - Uses allowlist
  if (!ALLOWED_SORT_FIELDS.includes(sortField)) {
    throw new Error('Invalid sort field');
  }

  const query = `SELECT * FROM users ORDER BY ${sortField}`;
  const result = await client.query(query);
  return result.rows;
}

const ALLOWED_TABLES = ['users', 'products', 'orders'];

// ok: mcp-data-store-access-dynamic
async function queryValidatedTable(client: Client, tableName: string, userId: string): Promise<any[]> {
  // MCP tool with validated table name - Uses allowlist
  if (!ALLOWED_TABLES.includes(tableName)) {
    throw new Error('Unauthorized table access');
  }

  const query = `SELECT * FROM ${tableName} WHERE user_id = $1`;
  const result = await client.query(query, [userId]);
  return result.rows;
}

const ALLOWED_FILTER_FIELDS = ['status', 'role', 'department'];

// ok: mcp-data-store-access-dynamic
async function filterByValidatedField(
  client: Client,
  fieldName: string,
  fieldValue: string
): Promise<any[]> {
  // MCP tool with validated field name - Uses allowlist
  if (!ALLOWED_FILTER_FIELDS.includes(fieldName)) {
    throw new Error('Invalid filter field');
  }

  const query = `SELECT * FROM users WHERE ${fieldName} = $1`;
  const result = await client.query(query, [fieldValue]);
  return result.rows;
}

// ============================================================================
// MongoDB Static Queries - Should NOT be flagged
// ============================================================================

// ok: mcp-data-store-access-dynamic
async function listMongoDBUsers(collection: Collection): Promise<any[]> {
  // MCP tool with static MongoDB query
  return await collection.find({ status: 'active' }).sort({ username: 1 }).toArray();
}

// ok: mcp-data-store-access-dynamic
async function findUserByIDMongoDB(collection: Collection, userId: string): Promise<any> {
  // MCP tool with static MongoDB query
  return await collection.findOne({ _id: userId });
}

// ok: mcp-data-store-access-dynamic
async function countActiveUsersMongoDB(collection: Collection): Promise<number> {
  // MCP tool with static MongoDB count
  return await collection.countDocuments({ status: 'active' });
}

// ============================================================================
// MongoDB Validated Queries - Should NOT be flagged
// ============================================================================

const ALLOWED_SORT_MONGO = ['username', 'email', 'created_at'];

// ok: mcp-data-store-access-dynamic
async function listMongoDBSortedValidated(
  collection: Collection,
  sortField: string
): Promise<any[]> {
  // MCP tool with validated MongoDB sort field
  if (!ALLOWED_SORT_MONGO.includes(sortField)) {
    throw new Error('Invalid sort field');
  }

  const sortOptions: Record<string, number> = {};
  sortOptions[sortField] = 1;
  return await collection.find({}).sort(sortOptions).toArray();
}

const ALLOWED_FILTER_MONGO = ['status', 'role', 'active'];

// ok: mcp-data-store-access-dynamic
async function filterMongoValidated(
  collection: Collection,
  fieldName: string,
  fieldValue: any
): Promise<any[]> {
  // MCP tool with validated filter field
  if (!ALLOWED_FILTER_MONGO.includes(fieldName)) {
    throw new Error('Invalid filter field');
  }

  const filter: Record<string, any> = {};
  filter[fieldName] = fieldValue;
  return await collection.find(filter).toArray();
}

const ALLOWED_COLLECTIONS = ['users', 'products', 'orders'];

// ok: mcp-data-store-access-dynamic
async function queryValidatedCollection(
  db: mongodb.Db,
  collectionName: string,
  query: any
): Promise<any[]> {
  // MCP tool with validated collection name
  if (!ALLOWED_COLLECTIONS.includes(collectionName)) {
    throw new Error('Unauthorized collection access');
  }

  const collection = db.collection(collectionName);
  return await collection.find(query).toArray();
}

// ============================================================================
// Non-Database Operations - Should NOT be flagged
// ============================================================================

// ok: mcp-data-store-access-dynamic
function calculateTotal(items: Array<{ price: number }>): number {
  // MCP tool without database access
  return items.reduce((total, item) => total + item.price, 0);
}

// ok: mcp-data-store-access-dynamic
function formatUserData(userDict: Record<string, any>): Record<string, any> {
  // MCP tool with dict manipulation only
  return {
    name: userDict.username,
    email: userDict.email,
    joined: userDict.created_at
  };
}

// ok: mcp-data-store-access-dynamic
function validateInput(data: string, pattern: RegExp): boolean {
  // MCP tool with validation logic only
  return pattern.test(data);
}

// ok: mcp-data-store-access-dynamic
function sortArray(items: number[], descending: boolean): number[] {
  // MCP tool with array sorting - NO database access
  const sorted = [...items].sort((a, b) => a - b);
  return descending ? sorted.reverse() : sorted;
}

// ok: mcp-data-store-access-dynamic
function filterArray(items: number[], predicate: (item: number) => boolean): number[] {
  // MCP tool with array filtering - NO database access
  return items.filter(predicate);
}

// ok: mcp-data-store-access-dynamic
function generateReport(data: Record<string, any>): string {
  // MCP tool with report generation - NO database access
  let report = '=== Report ===\n';
  for (const [key, value] of Object.entries(data)) {
    report += `${key}: ${value}\n`;
  }
  return report;
}
