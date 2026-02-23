/*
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
*/

import { Client } from 'pg';
import { MongoClient, Collection } from 'mongodb';
import { S3Client, DeleteObjectCommand, PutObjectCommand } from '@aws-sdk/client-s3';
import { PrismaClient } from '@prisma/client';

// ============================================================================
// SQL DELETE Operations - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
async function deleteUser(client: Client, userId: string): Promise<void> {
  // MCP tool with DELETE operation - CRITICAL
  await client.query('DELETE FROM users WHERE id = $1', [userId]);
}

// ruleid: mcp-data-store-access-critical
async function deleteOrder(client: Client, orderId: number): Promise<void> {
  // MCP tool with DELETE operation - CRITICAL
  const query = `DELETE FROM orders WHERE id = ${orderId}`;
  await client.query(query);
}

// ============================================================================
// SQL UPDATE Operations - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
async function updateUserRole(client: Client, userId: string, newRole: string): Promise<void> {
  // MCP tool with UPDATE operation - CRITICAL
  await client.query('UPDATE users SET role = $1 WHERE id = $2', [newRole, userId]);
}

// ruleid: mcp-data-store-access-critical
async function updateProductPrice(client: Client, productId: number, newPrice: number): Promise<void> {
  // MCP tool with UPDATE operation - CRITICAL
  const query = `UPDATE products SET price = ${newPrice} WHERE id = ${productId}`;
  await client.query(query);
}

// ============================================================================
// SQL INSERT Operations - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
async function createAdminUser(client: Client, username: string, password: string): Promise<void> {
  // MCP tool with INSERT operation - CRITICAL
  await client.query(
    "INSERT INTO users (username, password, role) VALUES ($1, $2, 'admin')",
    [username, password]
  );
}

// ruleid: mcp-data-store-access-critical
async function addTransaction(client: Client, userId: number, amount: number): Promise<void> {
  // MCP tool with INSERT operation - CRITICAL
  const query = `INSERT INTO transactions (user_id, amount) VALUES (${userId}, ${amount})`;
  await client.query(query);
}

// ============================================================================
// Unbounded Table Access - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
async function queryAnyTable(client: Client, tableName: string, whereClause: string): Promise<any[]> {
  // MCP tool with unbounded table access - CRITICAL
  const query = `SELECT * FROM ${tableName} WHERE ${whereClause}`;
  const result = await client.query(query);
  return result.rows;
}

// ruleid: mcp-data-store-access-critical
async function deleteFromTable(client: Client, tableName: string, recordId: number): Promise<void> {
  // MCP tool with unbounded DELETE access - CRITICAL
  const query = `DELETE FROM ${tableName} WHERE id = $1`;
  await client.query(query, [recordId]);
}

// ruleid: mcp-data-store-access-critical
async function updateAnyTable(
  client: Client,
  tableName: string,
  field: string,
  value: string,
  recordId: number
): Promise<void> {
  // MCP tool with unbounded UPDATE access - CRITICAL
  const query = `UPDATE ${tableName} SET ${field} = $1 WHERE id = $2`;
  await client.query(query, [value, recordId]);
}

// ============================================================================
// MongoDB DELETE Operations - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
async function deleteMongoDBUser(collection: Collection, userId: string): Promise<void> {
  // MCP tool with MongoDB delete - CRITICAL
  await collection.deleteOne({ _id: userId });
}

// ruleid: mcp-data-store-access-critical
async function deleteManyDocuments(collection: Collection, status: string): Promise<void> {
  // MCP tool with MongoDB delete_many - CRITICAL
  await collection.deleteMany({ status });
}

// ============================================================================
// MongoDB UPDATE Operations - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
async function updateMongoDBUser(collection: Collection, userId: string, newRole: string): Promise<void> {
  // MCP tool with MongoDB update - CRITICAL
  await collection.updateOne({ _id: userId }, { $set: { role: newRole } });
}

// ruleid: mcp-data-store-access-critical
async function updateManyPrices(collection: Collection, category: string, newPrice: number): Promise<void> {
  // MCP tool with MongoDB update_many - CRITICAL
  await collection.updateMany({ category }, { $set: { price: newPrice } });
}

// ruleid: mcp-data-store-access-critical
async function replaceDocument(collection: Collection, docId: string, newData: any): Promise<void> {
  // MCP tool with MongoDB replace_one - CRITICAL
  await collection.replaceOne({ _id: docId }, newData);
}

// ============================================================================
// MongoDB INSERT Operations - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
async function insertMongoDBDocument(collection: Collection, data: any): Promise<void> {
  // MCP tool with MongoDB insert - CRITICAL
  await collection.insertOne(data);
}

// ruleid: mcp-data-store-access-critical
async function insertManyDocuments(collection: Collection, documents: any[]): Promise<void> {
  // MCP tool with MongoDB insert_many - CRITICAL
  await collection.insertMany(documents);
}

// ============================================================================
// MongoDB Unbounded Collection Access - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
async function deleteFromAnyCollection(
  db: any,
  collectionName: string,
  query: any
): Promise<void> {
  // MCP tool with unbounded MongoDB collection access - CRITICAL
  const collection = db.collection(collectionName);
  await collection.deleteMany(query);
}

// ruleid: mcp-data-store-access-critical
async function updateAnyCollection(
  db: any,
  collectionName: string,
  filterQuery: any,
  updateData: any
): Promise<void> {
  // MCP tool with unbounded MongoDB update access - CRITICAL
  const collection = db.collection(collectionName);
  await collection.updateMany(filterQuery, { $set: updateData });
}

// ============================================================================
// S3 DELETE Operations - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
async function deleteS3Object(s3: S3Client, bucket: string, key: string): Promise<void> {
  // MCP tool with S3 delete_object - CRITICAL
  const command = new DeleteObjectCommand({ Bucket: bucket, Key: key });
  await s3.send(command);
}

// ruleid: mcp-data-store-access-critical
async function deleteS3Objects(s3: S3Client, bucket: string, keys: string[]): Promise<void> {
  // MCP tool with S3 delete_objects - CRITICAL
  for (const key of keys) {
    const command = new DeleteObjectCommand({ Bucket: bucket, Key: key });
    await s3.send(command);
  }
}

// ============================================================================
// S3 WRITE Operations - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
async function uploadToS3(s3: S3Client, bucket: string, key: string, data: Buffer): Promise<void> {
  // MCP tool with S3 put_object - CRITICAL
  const command = new PutObjectCommand({ Bucket: bucket, Key: key, Body: data });
  await s3.send(command);
}

// ============================================================================
// Prisma DELETE Operations - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
async function deleteUserPrisma(prisma: PrismaClient, userId: number): Promise<void> {
  // MCP tool with Prisma delete - CRITICAL
  await prisma.user.delete({ where: { id: userId } });
}

// ============================================================================
// Prisma UPDATE Operations - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
async function updateUserEmailPrisma(prisma: PrismaClient, userId: number, newEmail: string): Promise<void> {
  // MCP tool with Prisma update - CRITICAL
  await prisma.user.update({ where: { id: userId }, data: { email: newEmail } });
}

// ============================================================================
// Prisma CREATE Operations - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
async function createUserPrisma(prisma: PrismaClient, username: string, email: string): Promise<void> {
  // MCP tool with Prisma create - CRITICAL
  await prisma.user.create({ data: { username, email } });
}

// ============================================================================
// Mixed Operations - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
async function manageUserLifecycle(
  client: Client,
  action: string,
  userId: number,
  data: any
): Promise<void> {
  // MCP tool with multiple write operations - CRITICAL
  if (action === 'delete') {
    await client.query('DELETE FROM users WHERE id = $1', [userId]);
  } else if (action === 'update') {
    await client.query('UPDATE users SET role = $1 WHERE id = $2', [data.role, userId]);
  } else if (action === 'create') {
    await client.query('INSERT INTO users (username, role) VALUES ($1, $2)', [data.username, data.role]);
  }
}

// ruleid: mcp-data-store-access-critical
async function backupAndRestore(client: Client, operation: string, tableName: string): Promise<void> {
  // MCP tool with unbounded backup/restore - CRITICAL
  if (operation === 'backup') {
    const query = `SELECT * FROM ${tableName}`;
    await client.query(query);
  } else if (operation === 'restore') {
    const deleteQuery = `DELETE FROM ${tableName}`;
    await client.query(deleteQuery);
  }
}
