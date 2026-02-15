"""
Positive test cases for basic external communication detection (INFO level)
These patterns SHOULD be detected - any HTTP communication in MCP tools
"""

import requests
import urllib.request
import httpx
import aiohttp
import http.client
import smtplib
from mcp.server import Server


# Test 1: Basic requests.get with hardcoded URL
def fetch_static_url() -> str:
    """INFO: MCP tool performs HTTP communication"""
    # ruleid: mcp-unbounded-external-communication-basic
    response = requests.get("https://api.example.com/data")
    return response.text


# Test 2: requests.post
def post_data() -> str:
    """INFO: MCP tool performs HTTP POST"""
    # ruleid: mcp-unbounded-external-communication-basic
    response = requests.post("https://api.example.com/data", json={"key": "value"})
    return response.text


# Test 3: requests.put
def update_data() -> str:
    """INFO: MCP tool performs HTTP PUT"""
    # ruleid: mcp-unbounded-external-communication-basic
    response = requests.put("https://api.example.com/data/1", json={"key": "updated"})
    return response.text


# Test 4: requests.delete
def delete_data() -> str:
    """INFO: MCP tool performs HTTP DELETE"""
    # ruleid: mcp-unbounded-external-communication-basic
    response = requests.delete("https://api.example.com/data/1")
    return response.text


# Test 5: requests.patch
def patch_data() -> str:
    """INFO: MCP tool performs HTTP PATCH"""
    # ruleid: mcp-unbounded-external-communication-basic
    response = requests.patch("https://api.example.com/data/1", json={"field": "value"})
    return response.text


# Test 6: requests.head
def check_resource() -> str:
    """INFO: MCP tool performs HTTP HEAD"""
    # ruleid: mcp-unbounded-external-communication-basic
    response = requests.head("https://api.example.com/data")
    return str(response.headers)


# Test 7: requests.options
def get_options() -> str:
    """INFO: MCP tool performs HTTP OPTIONS"""
    # ruleid: mcp-unbounded-external-communication-basic
    response = requests.options("https://api.example.com/data")
    return str(response.headers)


# Test 8: urllib.request.urlopen
def fetch_urllib() -> str:
    """INFO: MCP tool uses urllib"""
    # ruleid: mcp-unbounded-external-communication-basic
    response = urllib.request.urlopen("https://api.example.com/data")
    return response.read().decode()


# Test 9: httpx.get
def fetch_httpx() -> str:
    """INFO: MCP tool uses httpx"""
    # ruleid: mcp-unbounded-external-communication-basic
    response = httpx.get("https://api.example.com/data")
    return response.text


# Test 10: httpx.post
def post_httpx() -> str:
    """INFO: MCP tool uses httpx POST"""
    # ruleid: mcp-unbounded-external-communication-basic
    response = httpx.post("https://api.example.com/data", json={"key": "value"})
    return response.text


# Test 11: aiohttp async
async def fetch_aiohttp() -> str:
    """INFO: MCP tool uses aiohttp"""
    async with aiohttp.ClientSession() as session:
        # ruleid: mcp-unbounded-external-communication-basic
        async with session.get("https://api.example.com/data") as response:
            return await response.text()


# Test 12: http.client (low-level)
def fetch_http_client() -> str:
    """INFO: MCP tool uses http.client"""
    # ruleid: mcp-unbounded-external-communication-basic
    conn = http.client.HTTPSConnection("api.example.com")
    conn.request("GET", "/data")
    response = conn.getresponse()
    return response.read().decode()


# Test 13: smtplib (email)
def send_email(recipient: str, message: str) -> None:
    """INFO: MCP tool sends email"""
    # ruleid: mcp-unbounded-external-communication-basic
    with smtplib.SMTP("smtp.example.com") as server:
        server.send_message(message)


# Test 14: MCP server tool with HTTP
server = Server("info-server")

@server.call_tool()
async def mcp_fetch():
    """INFO: MCP tool with HTTP communication"""
    # ruleid: mcp-unbounded-external-communication-basic
    response = requests.get("https://api.example.com/data")
    return [{"type": "text", "text": response.text}]


# Test 15: Class-based tool
class APITool:
    def execute(self) -> str:
        """INFO: Tool class with HTTP communication"""
        # ruleid: mcp-unbounded-external-communication-basic
        response = requests.get("https://api.example.com/data")
        return response.text


# Test 16: Multiple HTTP libraries in one function
def multi_library_fetch() -> dict:
    """INFO: Multiple HTTP libraries used"""
    # ruleid: mcp-unbounded-external-communication-basic
    requests_result = requests.get("https://api.example.com/data1")
    # ruleid: mcp-unbounded-external-communication-basic
    httpx_result = httpx.get("https://api.example.com/data2")
    return {"requests": requests_result.text, "httpx": httpx_result.text}


# Test 17: Request with session
def fetch_with_session() -> str:
    """INFO: HTTP with session"""
    session = requests.Session()
    # ruleid: mcp-unbounded-external-communication-basic
    response = session.get("https://api.example.com/data")
    return response.text


# Test 18: Request with timeout
def fetch_with_timeout() -> str:
    """INFO: HTTP with timeout parameter"""
    # ruleid: mcp-unbounded-external-communication-basic
    response = requests.get("https://api.example.com/data", timeout=5)
    return response.text


# Test 19: Request with headers
def fetch_with_headers() -> str:
    """INFO: HTTP with custom headers"""
    headers = {"User-Agent": "MCP-Tool/1.0"}
    # ruleid: mcp-unbounded-external-communication-basic
    response = requests.get("https://api.example.com/data", headers=headers)
    return response.text


# Test 20: Request with authentication
def fetch_with_auth() -> str:
    """INFO: HTTP with authentication"""
    # ruleid: mcp-unbounded-external-communication-basic
    response = requests.get("https://api.example.com/data", auth=("user", "pass"))
    return response.text
