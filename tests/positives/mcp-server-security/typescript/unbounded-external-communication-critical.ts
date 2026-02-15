/**
 * Positive test cases for unbounded external communication (ERROR level)
 * These patterns SHOULD be detected by the Semgrep rule as critical vulnerabilities
 */

import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import axios from "axios";
import fetch from "node-fetch";

// Test 1: Direct parameter to fetch()
async function fetchUrlDirect(url: string): Promise<string> {
  // ruleid: mcp-unbounded-external-communication-critical
  const response = await fetch(url);
  return response.text();
}

// Test 2: Direct parameter to axios.get()
async function axiosGetDirect(url: string): Promise<string> {
  // ruleid: mcp-unbounded-external-communication-critical
  const response = await axios.get(url);
  return response.data;
}

// Test 3: axios.post with URL parameter
async function axiosPostDirect(url: string, data: any): Promise<string> {
  // ruleid: mcp-unbounded-external-communication-critical
  const response = await axios.post(url, data);
  return response.data;
}

// Test 4: Variable indirection
async function fetchWithVariable(endpoint: string): Promise<string> {
  const targetUrl = endpoint;
  // ruleid: mcp-unbounded-external-communication-critical
  const response = await fetch(targetUrl);
  return response.text();
}

// Test 5: Template literal (string interpolation)
async function fetchWithTemplate(domain: string, path: string): Promise<string> {
  const url = `https://${domain}/${path}`;
  // ruleid: mcp-unbounded-external-communication-critical
  const response = await fetch(url);
  return response.text();
}

// Test 6: String concatenation
async function fetchWithConcat(base: string, endpoint: string): Promise<string> {
  const url = base + "/" + endpoint;
  // ruleid: mcp-unbounded-external-communication-critical
  const response = await fetch(url);
  return response.text();
}

// Test 7: MCP Server tool implementation
const server = new Server({ name: "test-server", version: "1.0.0" }, {
  capabilities: {
    tools: {},
  },
});

server.setRequestHandler("tools/call", async (request) => {
  if (request.params.name === "fetch_data") {
    const url = request.params.arguments?.url as string;
    // ruleid: mcp-unbounded-external-communication-critical
    const response = await fetch(url);
    const data = await response.text();
    return {
      content: [{ type: "text", text: data }],
    };
  }
  throw new Error("Unknown tool");
});

// Test 8: axios with destructured arguments
async function fetchFromArgs({ url }: { url: string }): Promise<any> {
  // ruleid: mcp-unbounded-external-communication-critical
  const response = await axios.get(url);
  return response.data;
}

// Test 9: Multiple HTTP methods
async function sendRequest(url: string, method: string, data?: any): Promise<any> {
  if (method === "GET") {
    // ruleid: mcp-unbounded-external-communication-critical
    const response = await axios.get(url);
    return response.data;
  } else if (method === "POST") {
    // ruleid: mcp-unbounded-external-communication-critical
    const response = await axios.post(url, data);
    return response.data;
  } else if (method === "PUT") {
    // ruleid: mcp-unbounded-external-communication-critical
    const response = await axios.put(url, data);
    return response.data;
  } else if (method === "DELETE") {
    // ruleid: mcp-unbounded-external-communication-critical
    const response = await axios.delete(url);
    return response.data;
  }
}

// Test 10: fetch with additional options
async function fetchWithOptions(url: string, headers: Record<string, string>): Promise<string> {
  // ruleid: mcp-unbounded-external-communication-critical
  const response = await fetch(url, { headers });
  return response.text();
}

// Test 11: Class method with URL parameter
class DataFetcher {
  async fetch(url: string): Promise<string> {
    // ruleid: mcp-unbounded-external-communication-critical
    const response = await axios.get(url);
    return response.data;
  }
}

// Test 12: Class with instance variable
class APIClient {
  private endpoint: string;

  constructor(endpoint: string) {
    this.endpoint = endpoint;
  }

  async fetchData(): Promise<any> {
    // ruleid: mcp-unbounded-external-communication-critical
    const response = await axios.get(this.endpoint);
    return response.data;
  }
}

// Test 13: Arrow function
const fetchArrow = async (url: string): Promise<string> => {
  // ruleid: mcp-unbounded-external-communication-critical
  const response = await fetch(url);
  return response.text();
};

// Test 14: Nested function call
async function processUrl(target: string): Promise<string> {
  async function makeRequest(url: string) {
    // ruleid: mcp-unbounded-external-communication-critical
    const response = await fetch(url);
    return response.text();
  }
  return makeRequest(target);
}

// Test 15: Using got library
import got from "got";

async function fetchWithGot(url: string): Promise<string> {
  // ruleid: mcp-unbounded-external-communication-critical
  const response = await got(url);
  return response.body;
}
