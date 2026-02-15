/**
 * Positive test cases for basic external communication detection (INFO level)
 * These patterns SHOULD be detected - any HTTP communication in MCP tools
 */

import fetch from "node-fetch";
import axios from "axios";
import got from "got";
import * as https from "https";
import * as http from "http";

// Test 1: Basic fetch with hardcoded URL
async function fetchStatic(): Promise<string> {
  // ruleid: mcp-unbounded-external-communication-basic
  const response = await fetch("https://api.example.com/data");
  return response.text();
}

// Test 2: axios.get
async function axiosGet(): Promise<any> {
  // ruleid: mcp-unbounded-external-communication-basic
  const response = await axios.get("https://api.example.com/data");
  return response.data;
}

// Test 3: axios.post
async function axiosPost(): Promise<any> {
  // ruleid: mcp-unbounded-external-communication-basic
  const response = await axios.post("https://api.example.com/data", { key: "value" });
  return response.data;
}

// Test 4: axios.put
async function axiosPut(): Promise<any> {
  // ruleid: mcp-unbounded-external-communication-basic
  const response = await axios.put("https://api.example.com/data/1", { key: "updated" });
  return response.data;
}

// Test 5: axios.delete
async function axiosDelete(): Promise<any> {
  // ruleid: mcp-unbounded-external-communication-basic
  const response = await axios.delete("https://api.example.com/data/1");
  return response.data;
}

// Test 6: axios.patch
async function axiosPatch(): Promise<any> {
  // ruleid: mcp-unbounded-external-communication-basic
  const response = await axios.patch("https://api.example.com/data/1", { field: "value" });
  return response.data;
}

// Test 7: axios.head
async function axiosHead(): Promise<any> {
  // ruleid: mcp-unbounded-external-communication-basic
  const response = await axios.head("https://api.example.com/data");
  return response.headers;
}

// Test 8: axios.options
async function axiosOptions(): Promise<any> {
  // ruleid: mcp-unbounded-external-communication-basic
  const response = await axios.options("https://api.example.com/data");
  return response.headers;
}

// Test 9: got library
async function gotRequest(): Promise<string> {
  // ruleid: mcp-unbounded-external-communication-basic
  const response = await got("https://api.example.com/data");
  return response.body;
}

// Test 10: got.post
async function gotPost(): Promise<string> {
  // ruleid: mcp-unbounded-external-communication-basic
  const response = await got.post("https://api.example.com/data", { json: { key: "value" } });
  return response.body;
}

// Test 11: https.get (Node.js built-in)
function httpsGet(): Promise<string> {
  return new Promise((resolve, reject) => {
    // ruleid: mcp-unbounded-external-communication-basic
    https.get("https://api.example.com/data", (res) => {
      let data = "";
      res.on("data", (chunk) => (data += chunk));
      res.on("end", () => resolve(data));
    }).on("error", reject);
  });
}

// Test 12: https.request
function httpsRequest(): Promise<string> {
  return new Promise((resolve, reject) => {
    // ruleid: mcp-unbounded-external-communication-basic
    const req = https.request("https://api.example.com/data", (res) => {
      let data = "";
      res.on("data", (chunk) => (data += chunk));
      res.on("end", () => resolve(data));
    });
    req.on("error", reject);
    req.end();
  });
}

// Test 13: http.get
function httpGet(): Promise<string> {
  return new Promise((resolve, reject) => {
    // ruleid: mcp-unbounded-external-communication-basic
    http.get("http://api.example.com/data", (res) => {
      let data = "";
      res.on("data", (chunk) => (data += chunk));
      res.on("end", () => resolve(data));
    }).on("error", reject);
  });
}

// Test 14: fetch with POST
async function fetchPost(): Promise<string> {
  // ruleid: mcp-unbounded-external-communication-basic
  const response = await fetch("https://api.example.com/data", {
    method: "POST",
    body: JSON.stringify({ key: "value" }),
  });
  return response.text();
}

// Test 15: fetch with headers
async function fetchWithHeaders(): Promise<string> {
  // ruleid: mcp-unbounded-external-communication-basic
  const response = await fetch("https://api.example.com/data", {
    headers: { "User-Agent": "MCP-Tool/1.0" },
  });
  return response.text();
}

// Test 16: axios with timeout
async function axiosWithTimeout(): Promise<any> {
  // ruleid: mcp-unbounded-external-communication-basic
  const response = await axios.get("https://api.example.com/data", { timeout: 5000 });
  return response.data;
}

// Test 17: axios with authentication
async function axiosWithAuth(): Promise<any> {
  // ruleid: mcp-unbounded-external-communication-basic
  const response = await axios.get("https://api.example.com/data", {
    auth: { username: "user", password: "pass" },
  });
  return response.data;
}

// Test 18: axios instance
const axiosInstance = axios.create({ baseURL: "https://api.example.com" });

async function axiosInstanceGet(): Promise<any> {
  // ruleid: mcp-unbounded-external-communication-basic
  const response = await axiosInstance.get("/data");
  return response.data;
}

// Test 19: Multiple HTTP libraries in one function
async function multiLibraryFetch(): Promise<any> {
  // ruleid: mcp-unbounded-external-communication-basic
  const fetchResult = await fetch("https://api.example.com/data1");
  // ruleid: mcp-unbounded-external-communication-basic
  const axiosResult = await axios.get("https://api.example.com/data2");

  return {
    fetch: await fetchResult.text(),
    axios: axiosResult.data,
  };
}

// Test 20: Class-based tool
class APITool {
  async execute(): Promise<string> {
    // ruleid: mcp-unbounded-external-communication-basic
    const response = await fetch("https://api.example.com/data");
    return response.text();
  }
}
