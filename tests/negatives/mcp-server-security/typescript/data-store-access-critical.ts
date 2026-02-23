/*
Negative test cases for ERROR level data store access in MCP tools.
These cases SHOULD NOT be detected by the rule.

Tests cover:
- SQL SELECT operations (read-only)
- NoSQL find operations (read-only)
- Object store read operations
- Functions without database access
*/

import { Client } from 'pg';
import { MongoClient, Collection } from 'mongodb';
import { S3Client, GetObjectCommand, ListObjectsV2Command } from '@aws-sdk/client-s3';
import { PrismaClient } from '@prisma/client';

// ============================================================================
// SQL READ Operations - Should NOT be flagged
// ============================================================================

// ok: mcp-data-store-access-critical
async function getUserByID(client: Client, userId: string): Promise<any> {
  // MCP tool with SELECT only - NOT write/delete
  const result = await client.query('SELECT * FROM users WHERE id = $1', [userId]);
  return result.rows[0];
}

// ok: mcp-data-store-access-critical
async function listAllUsers(client: Client): Promise<any[]> {
  // MCP tool with SELECT only - NOT write/delete
  const result = await client.query('SELECT id, username, email FROM users');
  return result.rows;
}

// ok: mcp-data-store-access-critical
async function searchUsers(client: Client, searchTerm: string): Promise<any[]> {
  // MCP tool with LIKE query - NOT write/delete
  const result = await client.query(
    'SELECT * FROM users WHERE username LIKE $1',
    [`%${searchTerm}%`]
  );
  return result.rows;
}

// ok: mcp-data-store-access-critical
async function countActiveUsers(client: Client): Promise<number> {
  // MCP tool with COUNT query - NOT write/delete
  const result = await client.query("SELECT COUNT(*) FROM users WHERE status = 'active'");
  return parseInt(result.rows[0].count);
}

// ok: mcp-data-store-access-critical
async function getUserWithOrders(client: Client, userId: string): Promise<any> {
  // MCP tool with JOIN query - NOT write/delete
  const result = await client.query(
    'SELECT u.*, o.* FROM users u LEFT JOIN orders o ON u.id = o.user_id WHERE u.id = $1',
    [userId]
  );
  return result.rows;
}

// ============================================================================
// MongoDB READ Operations - Should NOT be flagged
// ============================================================================

// ok: mcp-data-store-access-critical
async function findMongoDBUser(collection: Collection, userId: string): Promise<any> {
  // MCP tool with find_one only - NOT write/delete
  return await collection.findOne({ _id: userId });
}

// ok: mcp-data-store-access-critical
async function listMongoDBUsers(collection: Collection, limit: number): Promise<any[]> {
  // MCP tool with find only - NOT write/delete
  return await collection.find({}).limit(limit).toArray();
}

// ok: mcp-data-store-access-critical
async function countMongoDBDocuments(collection: Collection, status: string): Promise<number> {
  // MCP tool with count only - NOT write/delete
  return await collection.countDocuments({ status });
}

// ok: mcp-data-store-access-critical
async function aggregateSales(collection: Collection): Promise<any[]> {
  // MCP tool with aggregation only - NOT write/delete
  return await collection.aggregate([
    { $group: { _id: '$product', total: { $sum: '$amount' } } }
  ]).toArray();
}

// ============================================================================
// S3 READ Operations - Should NOT be flagged
// ============================================================================

// ok: mcp-data-store-access-critical
async function getS3Object(s3: S3Client, bucket: string, key: string): Promise<any> {
  // MCP tool with get_object only - NOT write/delete
  const command = new GetObjectCommand({ Bucket: bucket, Key: key });
  return await s3.send(command);
}

// ok: mcp-data-store-access-critical
async function listS3Objects(s3: S3Client, bucket: string, prefix: string): Promise<any> {
  // MCP tool with list_objects only - NOT write/delete
  const command = new ListObjectsV2Command({ Bucket: bucket, Prefix: prefix });
  return await s3.send(command);
}

// ============================================================================
// Prisma READ Operations - Should NOT be flagged
// ============================================================================

// ok: mcp-data-store-access-critical
async function findUsersPrisma(prisma: PrismaClient): Promise<any[]> {
  // MCP tool with Prisma find - NOT write/delete
  return await prisma.user.findMany();
}

// ok: mcp-data-store-access-critical
async function getUserPrisma(prisma: PrismaClient, userId: number): Promise<any> {
  // MCP tool with Prisma findUnique - NOT write/delete
  return await prisma.user.findUnique({ where: { id: userId } });
}

// ok: mcp-data-store-access-critical
async function countUsersPrisma(prisma: PrismaClient): Promise<number> {
  // MCP tool with Prisma count - NOT write/delete
  return await prisma.user.count();
}

// ============================================================================
// Non-Database Operations - Should NOT be flagged
// ============================================================================

// ok: mcp-data-store-access-critical
function calculateSum(numbers: number[]): number {
  // MCP tool without database access
  return numbers.reduce((sum, n) => sum + n, 0);
}

// ok: mcp-data-store-access-critical
function formatText(text: string, uppercase: boolean): string {
  // MCP tool with string manipulation only
  return uppercase ? text.toUpperCase() : text.toLowerCase();
}

// ok: mcp-data-store-access-critical
function validateEmail(email: string): boolean {
  // MCP tool with validation logic only
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return emailRegex.test(email);
}

// ok: mcp-data-store-access-critical
function processJSON(data: Record<string, any>): Record<string, any> {
  // MCP tool with JSON processing only
  return {
    ...data,
    processed: true,
    timestamp: new Date().toISOString()
  };
}

// ok: mcp-data-store-access-critical
function sortList(items: number[], reverse: boolean): number[] {
  // MCP tool with list sorting - NO database access
  const sorted = [...items].sort((a, b) => a - b);
  return reverse ? sorted.reverse() : sorted;
}

// ok: mcp-data-store-access-critical
function filterList(items: number[], predicate: 'even' | 'odd'): number[] {
  // MCP tool with list filtering - NO database access
  return items.filter(item =>
    predicate === 'even' ? item % 2 === 0 : item % 2 !== 0
  );
}

// ok: mcp-data-store-access-critical
function generateReport(data: Record<string, any>): string {
  // MCP tool with report generation - NO database access
  let report = '=== Report ===\n';
  for (const [key, value] of Object.entries(data)) {
    report += `${key}: ${value}\n`;
  }
  return report;
}

// ok: mcp-data-store-access-critical
function calculateStatistics(numbers: number[]): Record<string, number> {
  // MCP tool with calculations - NO database access
  if (numbers.length === 0) return {};

  const sum = numbers.reduce((acc, n) => acc + n, 0);
  const mean = sum / numbers.length;
  const max = Math.max(...numbers);
  const min = Math.min(...numbers);

  return { mean, sum, max, min };
}

// ok: mcp-data-store-access-critical
async function readLocalFile(filePath: string): Promise<string> {
  // MCP tool with file I/O - NO database access
  // Note: This is file system access, not database access
  const fs = require('fs').promises;
  return await fs.readFile(filePath, 'utf-8');
}

// ok: mcp-data-store-access-critical
async function writeLocalFile(filePath: string, content: string): Promise<void> {
  // MCP tool with file write - NO database access
  // Note: This is file system access, not database access
  const fs = require('fs').promises;
  await fs.writeFile(filePath, content, 'utf-8');
}

// ok: mcp-data-store-access-critical
function convertUnits(value: number, fromUnit: string, toUnit: string): number {
  // MCP tool with unit conversion - NO database access
  const conversions: Record<string, Record<string, number>> = {
    celsius: { fahrenheit: 9/5 },
    fahrenheit: { celsius: 5/9 }
  };

  return conversions[fromUnit]?.[toUnit]
    ? value * conversions[fromUnit][toUnit]
    : value;
}

// ok: mcp-data-store-access-critical
function encryptText(text: string, key: string): string {
  // MCP tool with encryption - NO database access
  // Simplified example
  return Buffer.from(text + key).toString('base64');
}
