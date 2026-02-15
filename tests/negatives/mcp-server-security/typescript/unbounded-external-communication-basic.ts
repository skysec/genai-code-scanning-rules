/**
 * Negative test cases for basic external communication detection (INFO level)
 * These patterns should NOT trigger - no HTTP communication
 */

import * as fs from "fs/promises";

// Test 1: File I/O operation
async function readLocalFile(filename: string): Promise<string> {
  // ok: mcp-unbounded-external-communication-basic
  const data = await fs.readFile(filename, "utf-8");
  return data;
}

// Test 2: Write to file
async function writeLocalFile(filename: string, content: string): Promise<void> {
  // ok: mcp-unbounded-external-communication-basic
  await fs.writeFile(filename, content);
}

// Test 3: JSON operations
function parseJson(data: string): any {
  // ok: mcp-unbounded-external-communication-basic
  return JSON.parse(data);
}

// Test 4: String operations
function processString(text: string): string {
  // ok: mcp-unbounded-external-communication-basic
  return text.toUpperCase().trim();
}

// Test 5: Mathematical operations
function calculate(a: number, b: number): number {
  // ok: mcp-unbounded-external-communication-basic
  return a + b;
}

// Test 6: Array operations
function processList(items: string[]): string[] {
  // ok: mcp-unbounded-external-communication-basic
  return items.map((item) => item.toUpperCase());
}

// Test 7: Object operations
function mergeObjects(obj1: any, obj2: any): any {
  // ok: mcp-unbounded-external-communication-basic
  return { ...obj1, ...obj2 };
}

// Test 8: Database-like operations (without actual HTTP)
function queryLocalData(query: string): any[] {
  // ok: mcp-unbounded-external-communication-basic
  const data = [
    { id: 1, name: "Alice" },
    { id: 2, name: "Bob" },
  ];
  return data.filter((item) => item.name.includes(query));
}

// Test 9: Commented HTTP code
async function exampleWithComments(): Promise<string> {
  // const response = await fetch("https://api.example.com");
  // return response.text();
  // ok: mcp-unbounded-external-communication-basic
  return "No actual HTTP call";
}

// Test 10: String that looks like URL
function getUrlString(): string {
  // ok: mcp-unbounded-external-communication-basic
  return "https://api.example.com/data";
}

// Test 11: Environment variable access
function getConfig(): string {
  // ok: mcp-unbounded-external-communication-basic
  return process.env.API_KEY || "default";
}

// Test 12: Class without HTTP
class DataProcessor {
  process(data: string): string {
    // ok: mcp-unbounded-external-communication-basic
    return data.trim().toLowerCase();
  }
}

// Test 13: Generator function
function* generateNumbers(n: number): Generator<number> {
  // ok: mcp-unbounded-external-communication-basic
  for (let i = 0; i < n; i++) {
    yield i;
  }
}

// Test 14: Promise without HTTP
async function delayedOperation(value: string): Promise<string> {
  // ok: mcp-unbounded-external-communication-basic
  return new Promise((resolve) => {
    setTimeout(() => resolve(value), 1000);
  });
}

// Test 15: Type guard
function isString(value: any): value is string {
  // ok: mcp-unbounded-external-communication-basic
  return typeof value === "string";
}

// Test 16: Event handling (no HTTP)
class EventManager {
  private handlers: Map<string, Function[]> = new Map();

  on(event: string, handler: Function): void {
    // ok: mcp-unbounded-external-communication-basic
    if (!this.handlers.has(event)) {
      this.handlers.set(event, []);
    }
    this.handlers.get(event)!.push(handler);
  }
}

// Test 17: Import statements (should not trigger)
async function importExample(): Promise<string> {
  // ok: mcp-unbounded-external-communication-basic
  const axios = await import("axios");
  const fetch = await import("node-fetch");
  return "Imports only";
}

// Test 18: Regex operations
function matchPattern(text: string, pattern: RegExp): boolean {
  // ok: mcp-unbounded-external-communication-basic
  return pattern.test(text);
}

// Test 19: Map/Filter/Reduce
function transformData(items: number[]): number {
  // ok: mcp-unbounded-external-communication-basic
  return items.filter((x) => x > 0).reduce((a, b) => a + b, 0);
}

// Test 20: Error handling
function safeOperation(value: string): string {
  try {
    // ok: mcp-unbounded-external-communication-basic
    return value.toUpperCase();
  } catch (error) {
    return "";
  }
}
