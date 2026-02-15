/**
 * Negative test cases for dynamic URL construction (WARNING level)
 * These safe patterns should NOT trigger the WARNING level rule
 */

import fetch from "node-fetch";

// Test 1: Fully static URL
async function fetchStatic(): Promise<string> {
  // ok: mcp-unbounded-external-communication-dynamic
  const url = "https://api.example.com/data";
  const response = await fetch(url);
  return response.text();
}

// Test 2: Resource ID appended to trusted base
async function fetchResource(resourceId: number): Promise<string> {
  // ok: mcp-unbounded-external-communication-dynamic
  const url = `https://api.example.com/resources/${resourceId}`;
  const response = await fetch(url);
  return response.text();
}

// Test 3: Path-only dynamic construction
async function fetchPath(pathSegment: string): Promise<string> {
  // Validate path segment
  if (!/^[a-zA-Z0-9]+$/.test(pathSegment)) {
    throw new Error("Invalid path");
  }
  // ok: mcp-unbounded-external-communication-dynamic
  const url = `https://api.example.com/${pathSegment}`;
  const response = await fetch(url);
  return response.text();
}

// Test 4: Query parameters using URLSearchParams
async function fetchWithParams(searchTerm: string): Promise<string> {
  const url = new URL("https://api.example.com/search");
  url.searchParams.append("q", searchTerm);
  // ok: mcp-unbounded-external-communication-dynamic
  const response = await fetch(url.toString());
  return response.text();
}

// Test 5: Multiple static URLs
async function fetchMultiple(): Promise<any> {
  // ok: mcp-unbounded-external-communication-dynamic
  const users = await fetch("https://api.example.com/users");
  // ok: mcp-unbounded-external-communication-dynamic
  const posts = await fetch("https://api.example.com/posts");

  return {
    users: await users.json(),
    posts: await posts.json(),
  };
}

// Test 6: String variable holding static URL
async function fetchFromVariable(): Promise<string> {
  // ok: mcp-unbounded-external-communication-dynamic
  const apiEndpoint = "https://api.example.com/data";
  const response = await fetch(apiEndpoint);
  return response.text();
}

// Test 7: Constant URL
const API_URL = "https://api.example.com";

async function fetchFromConstant(): Promise<string> {
  // ok: mcp-unbounded-external-communication-dynamic
  const response = await fetch(`${API_URL}/data`);
  return response.text();
}

// Test 8: Non-HTTP string concatenation
async function buildFilePath(directory: string, filename: string): Promise<string> {
  // ok: mcp-unbounded-external-communication-dynamic
  const path = directory + "/" + filename;
  const fs = await import("fs/promises");
  return fs.readFile(path, "utf-8");
}

// Test 9: Template literal with only static parts
async function fetchStaticTemplate(): Promise<string> {
  // ok: mcp-unbounded-external-communication-dynamic
  const url = `https://api.example.com/data`;
  const response = await fetch(url);
  return response.text();
}

// Test 10: Validated dynamic construction
const ALLOWED_SUBDOMAINS = ["api", "data", "cdn"];

async function fetchSubdomain(subdomain: string): Promise<string> {
  if (!ALLOWED_SUBDOMAINS.includes(subdomain)) {
    throw new Error("Invalid subdomain");
  }
  // ok: mcp-unbounded-external-communication-dynamic
  const url = `https://${subdomain}.example.com/data`;
  const response = await fetch(url);
  return response.text();
}

// Test 11: URL in comment (should never trigger)
async function exampleCommented(): Promise<string> {
  // const url = `https://${domain}/data`;
  // ok: mcp-unbounded-external-communication-dynamic
  const response = await fetch("https://api.example.com/data");
  return response.text();
}

// Test 12: Template literal for logging (not HTTP)
function logUrl(host: string): void {
  // ok: mcp-unbounded-external-communication-dynamic
  const message = `Connecting to ${host}`;
  console.log(message);
}

// Test 13: Hardcoded template substitution
async function fetchHardcodedTemplate(): Promise<string> {
  const protocol = "https";
  const domain = "api.example.com";
  // ok: mcp-unbounded-external-communication-dynamic
  const url = `${protocol}://${domain}/data`;
  const response = await fetch(url);
  return response.text();
}

// Test 14: Config with static fallback
async function fetchWithConfigFallback(config?: { apiUrl?: string }): Promise<string> {
  // ok: mcp-unbounded-external-communication-dynamic
  const url = config?.apiUrl || "https://api.example.com/data";
  const response = await fetch(url);
  return response.text();
}

// Test 15: Path validation before construction
async function fetchValidatedPath(resourceType: string, id: string): Promise<string> {
  const allowedTypes = ["users", "posts", "comments"];
  if (!allowedTypes.includes(resourceType)) {
    throw new Error("Invalid resource type");
  }
  if (!/^\d+$/.test(id)) {
    throw new Error("Invalid ID");
  }

  // ok: mcp-unbounded-external-communication-dynamic
  const url = `https://api.example.com/${resourceType}/${id}`;
  const response = await fetch(url);
  return response.text();
}
