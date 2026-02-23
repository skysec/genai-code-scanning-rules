/*
Positive test cases for INFO level data store access in MCP tools.
These cases SHOULD be detected by the rule.

Tests cover:
- Any SQL database access (read-only included)
- Any NoSQL database access
- Any object store access
- ORM queries
*/

import { Client } from 'pg';
import { Collection } from 'mongodb';
import { S3Client, GetObjectCommand, ListObjectsV2Command, HeadObjectCommand } from '@aws-sdk/client-s3';
import { PrismaClient } from '@prisma/client';

// ============================================================================
// SQL READ Operations - INFO
// ============================================================================

// ruleid: mcp-data-store-access-basic
async function getUserByID(client: Client, userId: string): Promise<any> {
  // MCP tool with SQL SELECT - INFO
  const result = await client.query('SELECT * FROM users WHERE id = $1', [userId]);
  return result.rows[0];
}

// ruleid: mcp-data-store-access-basic
async function listAllUsers(client: Client): Promise<any[]> {
  // MCP tool with SQL SELECT - INFO
  const result = await client.query('SELECT id, username, email FROM users');
  return result.rows;
}

// ruleid: mcp-data-store-access-basic
async function searchUsers(client: Client, searchTerm: string): Promise<any[]> {
  // MCP tool with LIKE query - INFO
  const result = await client.query(
    'SELECT * FROM users WHERE username LIKE $1',
    [`%${searchTerm}%`]
  );
  return result.rows;
}

// ruleid: mcp-data-store-access-basic
async function countActiveUsers(client: Client): Promise<number> {
  // MCP tool with COUNT query - INFO
  const result = await client.query("SELECT COUNT(*) FROM users WHERE status = 'active'");
  return parseInt(result.rows[0].count);
}

// ============================================================================
// MongoDB READ Operations - INFO
// ============================================================================

// ruleid: mcp-data-store-access-basic
async function findMongoDBUser(collection: Collection, userId: string): Promise<any> {
  // MCP tool with MongoDB find_one - INFO
  return await collection.findOne({ _id: userId });
}

// ruleid: mcp-data-store-access-basic
async function listMongoDBUsers(collection: Collection, limit: number): Promise<any[]> {
  // MCP tool with MongoDB find - INFO
  return await collection.find({}).limit(limit).toArray();
}

// ruleid: mcp-data-store-access-basic
async function countMongoDBDocuments(collection: Collection, status: string): Promise<number> {
  // MCP tool with MongoDB count - INFO
  return await collection.countDocuments({ status });
}

// ruleid: mcp-data-store-access-basic
async function aggregateMongoDBSales(collection: Collection): Promise<any[]> {
  // MCP tool with MongoDB aggregation - INFO
  return await collection.aggregate([
    { $group: { _id: '$product', total: { $sum: '$amount' } } }
  ]).toArray();
}

// ============================================================================
// S3 READ Operations - INFO
// ============================================================================

// ruleid: mcp-data-store-access-basic
async function getS3Object(s3: S3Client, bucket: string, key: string): Promise<any> {
  // MCP tool with S3 get_object - INFO
  const command = new GetObjectCommand({ Bucket: bucket, Key: key });
  return await s3.send(command);
}

// ruleid: mcp-data-store-access-basic
async function listS3Objects(s3: S3Client, bucket: string, prefix: string): Promise<any> {
  // MCP tool with S3 list - INFO
  const command = new ListObjectsV2Command({ Bucket: bucket, Prefix: prefix });
  return await s3.send(command);
}

// ruleid: mcp-data-store-access-basic
async function getS3Metadata(s3: S3Client, bucket: string, key: string): Promise<any> {
  // MCP tool with S3 head_object - INFO
  const command = new HeadObjectCommand({ Bucket: bucket, Key: key });
  return await s3.send(command);
}

// ============================================================================
// Prisma READ Operations - INFO
// ============================================================================

// ruleid: mcp-data-store-access-basic
async function queryUsersPrisma(prisma: PrismaClient): Promise<any[]> {
  // MCP tool with Prisma query - INFO
  return await prisma.user.findMany();
}

// ruleid: mcp-data-store-access-basic
async function getUserPrisma(prisma: PrismaClient, userId: number): Promise<any> {
  // MCP tool with Prisma find - INFO
  return await prisma.user.findUnique({ where: { id: userId } });
}

// ============================================================================
// Write Operations (also caught by ERROR level) - INFO
// ============================================================================

// ruleid: mcp-data-store-access-basic
async function deleteUser(client: Client, userId: string): Promise<void> {
  // MCP tool with DELETE - INFO (also ERROR level)
  await client.query('DELETE FROM users WHERE id = $1', [userId]);
}

// ruleid: mcp-data-store-access-basic
async function updateUserRole(client: Client, userId: string, newRole: string): Promise<void> {
  // MCP tool with UPDATE - INFO (also ERROR level)
  await client.query('UPDATE users SET role = $1 WHERE id = $2', [newRole, userId]);
}

// ruleid: mcp-data-store-access-basic
async function createUser(client: Client, username: string, email: string): Promise<void> {
  // MCP tool with INSERT - INFO (also ERROR level)
  await client.query(
    'INSERT INTO users (username, email) VALUES ($1, $2)',
    [username, email]
  );
}

// ============================================================================
// Mixed Database Operations - INFO
// ============================================================================

// ruleid: mcp-data-store-access-basic
async function getUserDashboard(client: Client, userId: string): Promise<any> {
  // MCP tool with multiple queries - INFO
  const userResult = await client.query('SELECT * FROM users WHERE id = $1', [userId]);
  const user = userResult.rows[0];

  const ordersResult = await client.query('SELECT * FROM orders WHERE user_id = $1', [userId]);
  const orders = ordersResult.rows;

  const totalResult = await client.query(
    'SELECT SUM(amount) as total FROM transactions WHERE user_id = $1',
    [userId]
  );
  const total = totalResult.rows[0].total;

  return { user, orders, total };
}

// ruleid: mcp-data-store-access-basic
async function searchAllCollections(db: any, searchTerm: string): Promise<any> {
  // MCP tool with multiple MongoDB collections - INFO
  const users = await db.collection('users').find({ name: new RegExp(searchTerm) }).toArray();
  const products = await db.collection('products').find({ name: new RegExp(searchTerm) }).toArray();
  const orders = await db.collection('orders').find({ status: searchTerm }).toArray();

  return { users, products, orders };
}

// ruleid: mcp-data-store-access-basic
async function getResourcesFromS3(s3: S3Client, bucket: string, keys: string[]): Promise<any[]> {
  // MCP tool with multiple S3 operations - INFO
  const results = [];
  for (const key of keys) {
    const command = new GetObjectCommand({ Bucket: bucket, Key: key });
    const result = await s3.send(command);
    results.push(result);
  }
  return results;
}
