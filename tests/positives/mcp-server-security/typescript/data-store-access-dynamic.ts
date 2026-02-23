/*
Positive test cases for WARNING level data store access in MCP tools.
These cases SHOULD be detected by the rule.

Tests cover:
- Dynamic query construction with template literals
- Dynamic table/collection names
- Dynamic field names in queries
- Dynamic sort/filter operations
*/

import { Client } from 'pg';
import { Collection } from 'mongodb';
import * as mongodb from 'mongodb';

// ============================================================================
// SQL Dynamic Query Construction - WARNING
// ============================================================================

// ruleid: mcp-data-store-access-dynamic
async function listUsersSorted(client: Client, sortField: string): Promise<any[]> {
  // MCP tool with dynamic ORDER BY - WARNING
  const query = `SELECT * FROM users ORDER BY ${sortField}`;
  const result = await client.query(query);
  return result.rows;
}

// ruleid: mcp-data-store-access-dynamic
async function filterUsersByField(
  client: Client,
  fieldName: string,
  fieldValue: string
): Promise<any[]> {
  // MCP tool with dynamic WHERE column - WARNING
  const query = `SELECT * FROM users WHERE ${fieldName} = $1`;
  const result = await client.query(query, [fieldValue]);
  return result.rows;
}

// ruleid: mcp-data-store-access-dynamic
async function queryWithDynamicColumn(
  client: Client,
  columnName: string,
  userId: string
): Promise<any[]> {
  // MCP tool with dynamic column selection - WARNING
  const query = `SELECT id, username, ${columnName} FROM users WHERE id = $1`;
  const result = await client.query(query, [userId]);
  return result.rows;
}

// ruleid: mcp-data-store-access-dynamic
async function searchWithDynamicOperator(
  client: Client,
  field: string,
  operator: string,
  value: string
): Promise<any[]> {
  // MCP tool with dynamic operator - WARNING
  const query = `SELECT * FROM users WHERE ${field} ${operator} $1`;
  const result = await client.query(query, [value]);
  return result.rows;
}

// ============================================================================
// SQL Dynamic Table Names - WARNING
// ============================================================================

// ruleid: mcp-data-store-access-dynamic
async function queryAnyTable(
  client: Client,
  tableName: string,
  whereClause: string
): Promise<any[]> {
  // MCP tool with dynamic table name - WARNING
  const query = `SELECT * FROM ${tableName} WHERE ${whereClause}`;
  const result = await client.query(query);
  return result.rows;
}

// ruleid: mcp-data-store-access-dynamic
async function getRecordFromTable(
  client: Client,
  tableName: string,
  recordId: string
): Promise<any> {
  // MCP tool with dynamic table name - WARNING
  const query = `SELECT * FROM ${tableName} WHERE id = $1`;
  const result = await client.query(query, [recordId]);
  return result.rows[0];
}

// ruleid: mcp-data-store-access-dynamic
async function countRecordsInTable(client: Client, tableName: string): Promise<number> {
  // MCP tool with dynamic table name - WARNING
  const query = `SELECT COUNT(*) FROM ${tableName}`;
  const result = await client.query(query);
  return parseInt(result.rows[0].count);
}

// ============================================================================
// MongoDB Dynamic Sort - WARNING
// ============================================================================

// ruleid: mcp-data-store-access-dynamic
async function listMongoDBSorted(
  collection: Collection,
  sortField: string,
  sortOrder: number
): Promise<any[]> {
  // MCP tool with dynamic sort field - WARNING
  const sortOptions: Record<string, number> = {};
  sortOptions[sortField] = sortOrder;
  return await collection.find({}).sort(sortOptions).toArray();
}

// ruleid: mcp-data-store-access-dynamic
async function sortByMultipleFields(
  collection: Collection,
  sortFields: string[]
): Promise<any[]> {
  // MCP tool with dynamic sort fields - WARNING
  const sortOptions: Record<string, number> = {};
  for (const field of sortFields) {
    sortOptions[field] = 1;
  }
  return await collection.find({}).sort(sortOptions).toArray();
}

// ============================================================================
// MongoDB Dynamic Filter Construction - WARNING
// ============================================================================

// ruleid: mcp-data-store-access-dynamic
async function filterByDynamicField(
  collection: Collection,
  fieldName: string,
  fieldValue: any
): Promise<any[]> {
  // MCP tool with dynamic filter field - WARNING
  const filter: Record<string, any> = {};
  filter[fieldName] = fieldValue;
  return await collection.find(filter).toArray();
}

// ruleid: mcp-data-store-access-dynamic
async function queryWithDynamicOperator(
  collection: Collection,
  field: string,
  operator: string,
  value: any
): Promise<any[]> {
  // MCP tool with dynamic MongoDB operator - WARNING
  const filter: Record<string, any> = {};
  filter[field] = { [operator]: value };
  return await collection.find(filter).toArray();
}

// ruleid: mcp-data-store-access-dynamic
async function updateDynamicField(
  collection: Collection,
  docId: string,
  fieldName: string,
  newValue: any
): Promise<void> {
  // MCP tool with dynamic update field - WARNING
  const update: Record<string, any> = {};
  update[fieldName] = newValue;
  await collection.updateOne({ _id: docId }, { $set: update });
}

// ============================================================================
// MongoDB Dynamic Collection Access - WARNING
// ============================================================================

// ruleid: mcp-data-store-access-dynamic
async function queryDynamicCollection(
  db: mongodb.Db,
  collectionName: string,
  query: any
): Promise<any[]> {
  // MCP tool with dynamic collection name - WARNING
  const collection = db.collection(collectionName);
  return await collection.find(query).toArray();
}

// ruleid: mcp-data-store-access-dynamic
async function getDocFromCollection(
  db: mongodb.Db,
  collectionName: string,
  docId: string
): Promise<any> {
  // MCP tool with dynamic collection name - WARNING
  const collection = db.collection(collectionName);
  return await collection.findOne({ _id: docId });
}

// ruleid: mcp-data-store-access-dynamic
async function updateInAnyCollection(
  db: mongodb.Db,
  collectionName: string,
  docId: string,
  updateData: any
): Promise<void> {
  // MCP tool with dynamic collection name - WARNING
  const collection = db.collection(collectionName);
  await collection.updateOne({ _id: docId }, { $set: updateData });
}

// ============================================================================
// Mixed Dynamic Patterns - WARNING
// ============================================================================

// ruleid: mcp-data-store-access-dynamic
async function complexDynamicQuery(
  client: Client,
  tableName: string,
  sortField: string,
  filterField: string,
  filterValue: string
): Promise<any[]> {
  // MCP tool with multiple dynamic components - WARNING
  const query = `SELECT * FROM ${tableName} WHERE ${filterField} = $1 ORDER BY ${sortField}`;
  const result = await client.query(query, [filterValue]);
  return result.rows;
}

// ruleid: mcp-data-store-access-dynamic
async function buildDynamicJoin(
  client: Client,
  leftTable: string,
  rightTable: string,
  joinColumn: string
): Promise<any[]> {
  // MCP tool with dynamic JOIN - WARNING
  const query = `
    SELECT * FROM ${leftTable} l
    JOIN ${rightTable} r ON l.${joinColumn} = r.${joinColumn}
  `;
  const result = await client.query(query);
  return result.rows;
}

// ruleid: mcp-data-store-access-dynamic
async function aggregateWithDynamicField(
  collection: Collection,
  groupByField: string,
  sumField: string
): Promise<any[]> {
  // MCP tool with dynamic aggregation fields - WARNING
  const pipeline = [
    {
      $group: {
        _id: `$${groupByField}`,
        total: { $sum: `$${sumField}` }
      }
    }
  ];
  return await collection.aggregate(pipeline).toArray();
}
