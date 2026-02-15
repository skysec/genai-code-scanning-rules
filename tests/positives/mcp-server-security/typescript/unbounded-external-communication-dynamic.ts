/**
 * Positive test cases for dynamic URL construction (WARNING level)
 * These patterns SHOULD be detected - URLs are constructed dynamically
 */

import axios from "axios";
import fetch from "node-fetch";

// Test 1: Template literal with variable domain
async function fetchTemplate(host: string, path: string): Promise<string> {
  // ruleid: mcp-unbounded-external-communication-dynamic
  const url = `https://${host}/${path}`;
  const response = await fetch(url);
  return response.text();
}

// Test 2: String concatenation
async function fetchConcatenated(domain: string): Promise<string> {
  // ruleid: mcp-unbounded-external-communication-dynamic
  const url = "https://" + domain + "/api/data";
  const response = await fetch(url);
  return response.text();
}

// Test 3: Dynamic scheme
async function fetchDynamicScheme(scheme: string, host: string): Promise<string> {
  // ruleid: mcp-unbounded-external-communication-dynamic
  const url = `${scheme}://${host}/data`;
  const response = await fetch(url);
  return response.text();
}

// Test 4: Partial validation (scheme check only)
async function fetchSchemeChecked(urlInput: string): Promise<string> {
  // ruleid: mcp-unbounded-external-communication-dynamic
  if (urlInput.startsWith("https://")) {
    const response = await fetch(urlInput);
    return response.text();
  }
  return "Invalid scheme";
}

// Test 5: URL builder with variables
async function buildUrl(subdomain: string, path: string): Promise<string> {
  // ruleid: mcp-unbounded-external-communication-dynamic
  const base = `https://${subdomain}.example.com`;
  const url = base + "/" + path;
  const response = await fetch(url);
  return response.text();
}

// Test 6: Multiple concatenations
async function buildComplexUrl(proto: string, host: string, port: string, path: string): Promise<string> {
  // ruleid: mcp-unbounded-external-communication-dynamic
  const url = proto + "://" + host + ":" + port + "/" + path;
  const response = await fetch(url);
  return response.text();
}

// Test 7: URL from configuration without full validation
interface Config {
  protocol: string;
  host: string;
  path: string;
}

async function fetchFromConfig(config: Config): Promise<string> {
  // ruleid: mcp-unbounded-external-communication-dynamic
  const url = `${config.protocol}://${config.host}/${config.path}`;
  const response = await fetch(url);
  return response.text();
}

// Test 8: Join method
async function fetchJoined(parts: string[]): Promise<string> {
  // ruleid: mcp-unbounded-external-communication-dynamic
  const url = parts.join("/");
  const response = await fetch(url);
  return response.text();
}

// Test 9: URL builder class
class URLBuilder {
  private baseDomain: string;

  constructor(baseDomain: string) {
    this.baseDomain = baseDomain;
  }

  build(path: string): string {
    // ruleid: mcp-unbounded-external-communication-dynamic
    return `https://${this.baseDomain}/${path}`;
  }
}

async function fetchFromBuilder(domain: string, path: string): Promise<string> {
  const builder = new URLBuilder(domain);
  const url = builder.build(path);
  const response = await fetch(url);
  return response.text();
}

// Test 10: Conditional URL construction
async function fetchConditional(useSsl: boolean, host: string): Promise<string> {
  // ruleid: mcp-unbounded-external-communication-dynamic
  const scheme = useSsl ? "https" : "http";
  const url = `${scheme}://${host}/data`;
  const response = await fetch(url);
  return response.text();
}

// Test 11: URL with port number
async function fetchWithPort(host: string, port: number, path: string): Promise<string> {
  // ruleid: mcp-unbounded-external-communication-dynamic
  const url = `https://${host}:${port}/${path}`;
  const response = await fetch(url);
  return response.text();
}

// Test 12: Query string construction
async function fetchWithQuery(base: string, params: Record<string, string>): Promise<string> {
  // ruleid: mcp-unbounded-external-communication-dynamic
  const query = Object.entries(params)
    .map(([k, v]) => `${k}=${v}`)
    .join("&");
  const url = base + "?" + query;
  const response = await fetch(url);
  return response.text();
}

// Test 13: Template with environment variable
async function fetchWithEnv(path: string): Promise<string> {
  // ruleid: mcp-unbounded-external-communication-dynamic
  const host = process.env.API_HOST || "api.example.com";
  const url = `https://${host}/${path}`;
  const response = await fetch(url);
  return response.text();
}

// Test 14: Using URL constructor with dynamic parts
async function fetchWithURLConstructor(host: string, path: string): Promise<string> {
  // ruleid: mcp-unbounded-external-communication-dynamic
  const url = new URL(`https://${host}/${path}`);
  const response = await fetch(url.toString());
  return response.text();
}

// Test 15: Axios with dynamic URL
async function axiosDynamic(endpoint: string, resource: string): Promise<any> {
  // ruleid: mcp-unbounded-external-communication-dynamic
  const url = `${endpoint}/${resource}`;
  const response = await axios.get(url);
  return response.data;
}
