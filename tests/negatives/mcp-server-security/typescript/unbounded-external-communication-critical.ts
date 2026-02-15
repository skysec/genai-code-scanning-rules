/**
 * Negative test cases for unbounded external communication (ERROR level)
 * These patterns should NOT be detected - they represent safe implementations
 */

import axios from "axios";
import fetch from "node-fetch";

// Test 1: Hardcoded URL (safe)
async function fetchHardcoded(): Promise<string> {
  // ok: mcp-unbounded-external-communication-critical
  const response = await fetch("https://api.example.com/data");
  return response.text();
}

// Test 2: Allowlist validation
const ALLOWED_DOMAINS = ["api.example.com", "trusted-service.com", "internal-api.company.com"];

function isAllowedDomain(url: string): boolean {
  const parsed = new URL(url);
  return ALLOWED_DOMAINS.includes(parsed.hostname);
}

async function fetchWithAllowlist(url: string): Promise<string> {
  if (!isAllowedDomain(url)) {
    throw new Error(`Domain ${new URL(url).hostname} not in allowlist`);
  }
  // ok: mcp-unbounded-external-communication-critical
  const response = await fetch(url);
  return response.text();
}

// Test 3: URL validation function
function validateUrl(url: string): boolean {
  try {
    const parsed = new URL(url);
    if (parsed.protocol !== "https:") {
      return false;
    }
    if (!ALLOWED_DOMAINS.includes(parsed.hostname)) {
      return false;
    }
    return true;
  } catch {
    return false;
  }
}

async function fetchValidated(url: string): Promise<string> {
  if (!validateUrl(url)) {
    throw new Error("Invalid URL");
  }
  // ok: mcp-unbounded-external-communication-critical
  const response = await fetch(url);
  return response.text();
}

// Test 4: Path parameter only (safe base URL)
async function fetchResource(resourceId: string): Promise<string> {
  const baseUrl = "https://api.example.com/resources";
  const url = `${baseUrl}/${resourceId}`;
  // ok: mcp-unbounded-external-communication-critical
  const response = await fetch(url);
  return response.text();
}

// Test 5: Query parameters only (safe base URL)
async function fetchWithParams(query: string): Promise<string> {
  const url = new URL("https://api.example.com/search");
  url.searchParams.append("q", query);
  // ok: mcp-unbounded-external-communication-critical
  const response = await fetch(url.toString());
  return response.text();
}

// Test 6: URL sanitization
function sanitizeUrl(url: string): string {
  const parsed = new URL(url);

  // Only allow https
  if (parsed.protocol !== "https:") {
    throw new Error("Only HTTPS allowed");
  }

  // Allowlist check
  if (!ALLOWED_DOMAINS.includes(parsed.hostname)) {
    throw new Error("Host not allowed");
  }

  return parsed.toString();
}

async function fetchSanitized(url: string): Promise<string> {
  const cleanUrl = sanitizeUrl(url);
  // ok: mcp-unbounded-external-communication-critical
  const response = await fetch(cleanUrl);
  return response.text();
}

// Test 7: Non-HTTP operation (should not trigger)
import * as fs from "fs/promises";

async function readFile(filename: string): Promise<string> {
  // ok: mcp-unbounded-external-communication-critical
  const data = await fs.readFile(filename, "utf-8");
  return data;
}

// Test 8: Commented code (should not trigger)
async function exampleFunction(url: string): Promise<string> {
  // const response = await fetch(url);
  // return response.text();
  // ok: mcp-unbounded-external-communication-critical
  return "No actual HTTP call";
}

// Test 9: Multiple hardcoded URLs
async function apiOperations(): Promise<any> {
  // ok: mcp-unbounded-external-communication-critical
  const users = await fetch("https://api.example.com/users");
  // ok: mcp-unbounded-external-communication-critical
  const posts = await fetch("https://api.example.com/posts");

  return {
    users: await users.json(),
    posts: await posts.json(),
  };
}

// Test 10: URL builder with validation
class SafeURLBuilder {
  private static BASE_URL = "https://api.example.com";

  static buildUrl(resource: string): string {
    // Only allow alphanumeric resource names
    if (!/^[a-zA-Z0-9]+$/.test(resource)) {
      throw new Error("Invalid resource name");
    }
    return `${this.BASE_URL}/${resource}`;
  }
}

async function fetchWithBuilder(resource: string): Promise<string> {
  const url = SafeURLBuilder.buildUrl(resource);
  // ok: mcp-unbounded-external-communication-critical
  const response = await fetch(url);
  return response.text();
}

// Test 11: Environment-based configuration (safe)
async function fetchFromConfig(): Promise<string> {
  const apiUrl = process.env.TRUSTED_API_URL || "https://api.example.com";
  // ok: mcp-unbounded-external-communication-critical
  const response = await fetch(`${apiUrl}/data`);
  return response.text();
}

// Test 12: Allowlist with protocol check
async function validateAndFetch(url: string): Promise<string> {
  const parsed = new URL(url);

  // Protocol check
  if (parsed.protocol !== "https:") {
    throw new Error("Only HTTPS allowed");
  }

  // Domain allowlist
  if (!ALLOWED_DOMAINS.includes(parsed.hostname)) {
    throw new Error("Domain not allowed");
  }

  // Path validation (no traversal)
  if (parsed.pathname.includes("..")) {
    throw new Error("Path traversal not allowed");
  }

  // ok: mcp-unbounded-external-communication-critical
  const response = await fetch(url);
  return response.text();
}

// Test 13: URL template with validation
async function fetchFromTemplate(resourceType: string, resourceId: string): Promise<string> {
  // Validate resource type against allowlist
  const allowedTypes = ["users", "posts", "comments"];
  if (!allowedTypes.includes(resourceType)) {
    throw new Error("Invalid resource type");
  }

  // Validate resource ID format
  if (!/^\d+$/.test(resourceId)) {
    throw new Error("Invalid resource ID");
  }

  const url = `https://api.example.com/${resourceType}/${resourceId}`;
  // ok: mcp-unbounded-external-communication-critical
  const response = await fetch(url);
  return response.text();
}

// Test 14: MCP Server with proper validation
import { Server } from "@modelcontextprotocol/sdk/server/index.js";

const server = new Server({ name: "safe-server", version: "1.0.0" }, {
  capabilities: { tools: {} },
});

server.setRequestHandler("tools/call", async (request) => {
  if (request.params.name === "safe_fetch_data") {
    const url = request.params.arguments?.url as string;

    const parsed = new URL(url);
    if (!ALLOWED_DOMAINS.includes(parsed.hostname)) {
      throw new Error("Domain not in allowlist");
    }

    // ok: mcp-unbounded-external-communication-critical
    const response = await fetch(url);
    const data = await response.text();

    return {
      content: [{ type: "text", text: data }],
    };
  }
  throw new Error("Unknown tool");
});

// Test 15: Validated subdomain
const ALLOWED_SUBDOMAINS = ["api", "data", "cdn"];

async function fetchSubdomain(subdomain: string): Promise<string> {
  if (!ALLOWED_SUBDOMAINS.includes(subdomain)) {
    throw new Error("Invalid subdomain");
  }

  const url = `https://${subdomain}.example.com/data`;
  // ok: mcp-unbounded-external-communication-critical
  const response = await fetch(url);
  return response.text();
}
