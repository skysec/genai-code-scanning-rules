/*
Negative test cases for INFO level data store access in MCP tools.
These cases SHOULD NOT be detected by the rule.

Tests cover:
- Functions without database/object store access
*/

// ============================================================================
// Non-Database Operations - Should NOT be flagged
// ============================================================================

// ok: mcp-data-store-access-basic
function calculateSum(numbers: number[]): number {
  // MCP tool without database access
  return numbers.reduce((sum, n) => sum + n, 0);
}

// ok: mcp-data-store-access-basic
function formatText(text: string, uppercase: boolean): string {
  // MCP tool with string manipulation only
  return uppercase ? text.toUpperCase() : text.toLowerCase();
}

// ok: mcp-data-store-access-basic
function validateEmail(email: string): boolean {
  // MCP tool with validation logic only
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return emailRegex.test(email);
}

// ok: mcp-data-store-access-basic
function processJSON(data: Record<string, any>): Record<string, any> {
  // MCP tool with JSON processing only
  return {
    ...data,
    processed: true,
    timestamp: new Date().toISOString()
  };
}

// ok: mcp-data-store-access-basic
function sortList(items: number[], reverse: boolean): number[] {
  // MCP tool with list sorting - NO database access
  const sorted = [...items].sort((a, b) => a - b);
  return reverse ? sorted.reverse() : sorted;
}

// ok: mcp-data-store-access-basic
function filterList(items: number[], predicate: 'even' | 'odd'): number[] {
  // MCP tool with list filtering - NO database access
  return items.filter(item =>
    predicate === 'even' ? item % 2 === 0 : item % 2 !== 0
  );
}

// ok: mcp-data-store-access-basic
function generateReport(data: Record<string, any>): string {
  // MCP tool with report generation - NO database access
  let report = '=== Report ===\n';
  for (const [key, value] of Object.entries(data)) {
    report += `${key}: ${value}\n`;
  }
  return report;
}

// ok: mcp-data-store-access-basic
function calculateStatistics(numbers: number[]): Record<string, number> {
  // MCP tool with calculations - NO database access
  if (numbers.length === 0) return {};

  const sum = numbers.reduce((acc, n) => acc + n, 0);
  const mean = sum / numbers.length;
  const max = Math.max(...numbers);
  const min = Math.min(...numbers);

  return { mean, sum, max, min };
}

// ok: mcp-data-store-access-basic
async function readLocalFile(filePath: string): Promise<string> {
  // MCP tool with file I/O - NO database access
  // Note: This is file system access, not database access
  const fs = require('fs').promises;
  return await fs.readFile(filePath, 'utf-8');
}

// ok: mcp-data-store-access-basic
async function writeLocalFile(filePath: string, content: string): Promise<void> {
  // MCP tool with file write - NO database access
  // Note: This is file system access, not database access
  const fs = require('fs').promises;
  await fs.writeFile(filePath, content, 'utf-8');
}

// ok: mcp-data-store-access-basic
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

// ok: mcp-data-store-access-basic
function encryptText(text: string, key: string): string {
  // MCP tool with encryption - NO database access
  // Simplified example
  return Buffer.from(text + key).toString('base64');
}

// ok: mcp-data-store-access-basic
async function fetchExternalAPI(url: string): Promise<any> {
  // MCP tool with HTTP request - NO database access
  // Note: This is HTTP/API call, not database access
  const response = await fetch(url);
  return await response.json();
}

// ok: mcp-data-store-access-basic
function parseXML(xmlString: string): Record<string, any> {
  // MCP tool with XML parsing - NO database access
  // Simplified example
  return { parsed: true, content: xmlString };
}

// ok: mcp-data-store-access-basic
function compressData(data: string): string {
  // MCP tool with compression - NO database access
  // Simplified example
  return Buffer.from(data).toString('base64');
}
