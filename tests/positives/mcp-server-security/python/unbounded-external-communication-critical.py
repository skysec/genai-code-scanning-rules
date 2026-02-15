"""
Positive test cases for unbounded external communication (ERROR level)
These patterns SHOULD be detected by the Semgrep rule as critical vulnerabilities
"""

import requests
import urllib.request
import httpx
import aiohttp
from mcp.server import Server
from mcp.types import Tool, TextContent


# Test 1: Direct parameter to requests.get()
def fetch_url_direct(url: str) -> str:
    """VULNERABLE: URL parameter flows directly to HTTP call"""
    # ruleid: mcp-unbounded-external-communication-critical
    response = requests.get(url)
    return response.text


# Test 2: Direct parameter to requests.post()
def post_data_direct(url: str, data: dict) -> str:
    """VULNERABLE: URL parameter flows directly to POST request"""
    # ruleid: mcp-unbounded-external-communication-critical
    response = requests.post(url, json=data)
    return response.text


# Test 3: Variable indirection
def fetch_with_variable(endpoint: str) -> str:
    """VULNERABLE: URL stored in variable, then used"""
    target_url = endpoint
    # ruleid: mcp-unbounded-external-communication-critical
    response = requests.get(target_url)
    return response.text


# Test 4: String interpolation (f-string)
def fetch_with_fstring(domain: str, path: str) -> str:
    """VULNERABLE: URL constructed with f-string from parameters"""
    url = f"https://{domain}/{path}"
    # ruleid: mcp-unbounded-external-communication-critical
    response = requests.get(url)
    return response.text


# Test 5: String concatenation
def fetch_with_concat(base: str, endpoint: str) -> str:
    """VULNERABLE: URL constructed with concatenation"""
    url = base + "/" + endpoint
    # ruleid: mcp-unbounded-external-communication-critical
    response = requests.get(url)
    return response.text


# Test 6: urllib.request
def fetch_urllib(url: str) -> str:
    """VULNERABLE: Using urllib instead of requests"""
    # ruleid: mcp-unbounded-external-communication-critical
    response = urllib.request.urlopen(url)
    return response.read().decode()


# Test 7: httpx library
def fetch_httpx(url: str) -> str:
    """VULNERABLE: Using httpx library"""
    # ruleid: mcp-unbounded-external-communication-critical
    response = httpx.get(url)
    return response.text


# Test 8: Async with aiohttp
async def fetch_aiohttp(url: str) -> str:
    """VULNERABLE: Using aiohttp for async requests"""
    async with aiohttp.ClientSession() as session:
        # ruleid: mcp-unbounded-external-communication-critical
        async with session.get(url) as response:
            return await response.text()


# Test 9: MCP tool implementation - direct usage
server = Server("test-server")

@server.call_tool()
async def fetch_data(url: str) -> list[TextContent]:
    """VULNERABLE: MCP tool with direct URL parameter usage"""
    # ruleid: mcp-unbounded-external-communication-critical
    response = requests.get(url)
    return [TextContent(type="text", text=response.text)]


# Test 10: MCP tool with arguments dict
@server.call_tool()
async def fetch_from_api(arguments: dict) -> list[TextContent]:
    """VULNERABLE: MCP tool extracting URL from arguments"""
    url = arguments.get("url")
    # ruleid: mcp-unbounded-external-communication-critical
    response = requests.get(url)
    return [TextContent(type="text", text=response.text)]


# Test 11: Multiple HTTP methods
def send_request(url: str, method: str, data: dict = None) -> str:
    """VULNERABLE: Multiple HTTP methods without validation"""
    if method == "GET":
        # ruleid: mcp-unbounded-external-communication-critical
        response = requests.get(url)
    elif method == "POST":
        # ruleid: mcp-unbounded-external-communication-critical
        response = requests.post(url, json=data)
    elif method == "PUT":
        # ruleid: mcp-unbounded-external-communication-critical
        response = requests.put(url, json=data)
    elif method == "DELETE":
        # ruleid: mcp-unbounded-external-communication-critical
        response = requests.delete(url)
    return response.text


# Test 12: Requests with additional parameters
def fetch_with_headers(url: str, headers: dict) -> str:
    """VULNERABLE: URL parameter with additional headers"""
    # ruleid: mcp-unbounded-external-communication-critical
    response = requests.get(url, headers=headers)
    return response.text


# Test 13: Nested function call
def process_url(target: str) -> str:
    """VULNERABLE: URL parameter through nested function"""
    def make_request(url):
        # ruleid: mcp-unbounded-external-communication-critical
        return requests.get(url).text
    return make_request(target)


# Test 14: Class method with URL parameter
class DataFetcher:
    def fetch(self, url: str) -> str:
        """VULNERABLE: Class method with URL parameter"""
        # ruleid: mcp-unbounded-external-communication-critical
        response = requests.get(url)
        return response.text


# Test 15: URL from object attribute
class APIClient:
    def __init__(self, endpoint: str):
        self.endpoint = endpoint

    def fetch_data(self) -> str:
        """VULNERABLE: URL from instance attribute"""
        # ruleid: mcp-unbounded-external-communication-critical
        response = requests.get(self.endpoint)
        return response.text
