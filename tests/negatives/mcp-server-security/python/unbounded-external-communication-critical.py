"""
Negative test cases for unbounded external communication (ERROR level)
These patterns should NOT be detected - they represent safe implementations
"""

import requests
import urllib.parse
from mcp.server import Server
from mcp.types import Tool, TextContent


# Test 1: Hardcoded URL (safe)
def fetch_hardcoded() -> str:
    """SAFE: Hardcoded, trusted URL"""
    # ok: mcp-unbounded-external-communication-critical
    response = requests.get("https://api.example.com/data")
    return response.text


# Test 2: Allowlist validation
ALLOWED_DOMAINS = ["api.example.com", "trusted-service.com", "internal-api.company.com"]

def fetch_with_allowlist(url: str) -> str:
    """SAFE: URL validated against allowlist"""
    parsed = urllib.parse.urlparse(url)
    if parsed.netloc not in ALLOWED_DOMAINS:
        raise ValueError(f"Domain {parsed.netloc} not in allowlist")

    # ok: mcp-unbounded-external-communication-critical
    response = requests.get(url)
    return response.text


# Test 3: Domain validation function
def is_allowed_domain(url: str) -> bool:
    """Helper to validate domain"""
    allowed = ["api.example.com", "trusted-service.com"]
    parsed = urllib.parse.urlparse(url)
    return parsed.netloc in allowed

def fetch_with_validation(url: str) -> str:
    """SAFE: URL validated before use"""
    if not is_allowed_domain(url):
        raise ValueError("Domain not allowed")

    # ok: mcp-unbounded-external-communication-critical
    response = requests.get(url)
    return response.text


# Test 4: Scheme and domain validation
def validate_url(url: str) -> bool:
    """Validate URL scheme and domain"""
    try:
        parsed = urllib.parse.urlparse(url)
        if parsed.scheme not in ["https"]:
            return False
        if parsed.netloc not in ["api.example.com", "trusted-api.com"]:
            return False
        return True
    except Exception:
        return False

def fetch_validated(url: str) -> str:
    """SAFE: Comprehensive URL validation"""
    if not validate_url(url):
        raise ValueError("Invalid URL")

    # ok: mcp-unbounded-external-communication-critical
    response = requests.get(url)
    return response.text


# Test 5: Path parameter only (safe base URL)
def fetch_resource(resource_id: str) -> str:
    """SAFE: Only resource ID is parameterized, base URL is hardcoded"""
    base_url = "https://api.example.com/resources"
    url = f"{base_url}/{resource_id}"

    # ok: mcp-unbounded-external-communication-critical
    response = requests.get(url)
    return response.text


# Test 6: Query parameters only (safe base URL)
def fetch_with_params(query: str) -> str:
    """SAFE: Only query parameters from user input, URL is hardcoded"""
    # ok: mcp-unbounded-external-communication-critical
    response = requests.get("https://api.example.com/search", params={"q": query})
    return response.text


# Test 7: URL sanitization
def sanitize_url(url: str) -> str:
    """Sanitize and validate URL"""
    parsed = urllib.parse.urlparse(url)

    # Only allow https
    if parsed.scheme != "https":
        raise ValueError("Only HTTPS allowed")

    # Allowlist check
    allowed_hosts = ["api.example.com"]
    if parsed.netloc not in allowed_hosts:
        raise ValueError("Host not allowed")

    # Reconstruct clean URL
    return urllib.parse.urlunparse(parsed)

def fetch_sanitized(url: str) -> str:
    """SAFE: URL sanitized before use"""
    clean_url = sanitize_url(url)

    # ok: mcp-unbounded-external-communication-critical
    response = requests.get(clean_url)
    return response.text


# Test 8: Non-HTTP operation (should not trigger)
def read_file(filename: str) -> str:
    """SAFE: File I/O, not HTTP"""
    # ok: mcp-unbounded-external-communication-critical
    with open(filename, 'r') as f:
        return f.read()


# Test 9: Commented code (should not trigger)
def example_function(url: str) -> str:
    """SAFE: HTTP call is commented out"""
    # response = requests.get(url)
    # return response.text
    # ok: mcp-unbounded-external-communication-critical
    return "No actual HTTP call"


# Test 10: MCP tool with proper validation
server = Server("safe-server")

@server.call_tool()
async def safe_fetch_data(url: str) -> list[TextContent]:
    """SAFE: MCP tool with allowlist validation"""
    parsed = urllib.parse.urlparse(url)
    if parsed.netloc not in ALLOWED_DOMAINS:
        raise ValueError("Domain not in allowlist")

    # ok: mcp-unbounded-external-communication-critical
    response = requests.get(url)
    return [TextContent(type="text", text=response.text)]


# Test 11: Hardcoded URLs with different HTTP methods
def api_operations() -> dict:
    """SAFE: All URLs are hardcoded"""
    # ok: mcp-unbounded-external-communication-critical
    get_result = requests.get("https://api.example.com/data")
    # ok: mcp-unbounded-external-communication-critical
    post_result = requests.post("https://api.example.com/data", json={"key": "value"})
    # ok: mcp-unbounded-external-communication-critical
    put_result = requests.put("https://api.example.com/data/1", json={"key": "updated"})
    # ok: mcp-unbounded-external-communication-critical
    delete_result = requests.delete("https://api.example.com/data/1")

    return {"get": get_result.text, "post": post_result.text}


# Test 12: URL builder with validation
class SafeURLBuilder:
    BASE_URL = "https://api.example.com"

    @staticmethod
    def build_url(resource: str) -> str:
        """Build URL with safe base"""
        # Only allow alphanumeric resource names
        if not resource.isalnum():
            raise ValueError("Invalid resource name")
        return f"{SafeURLBuilder.BASE_URL}/{resource}"

def fetch_with_builder(resource: str) -> str:
    """SAFE: URL built with validated components"""
    url = SafeURLBuilder.build_url(resource)
    # ok: mcp-unbounded-external-communication-critical
    response = requests.get(url)
    return response.text


# Test 13: Environment-based configuration (safe)
import os

def fetch_from_config() -> str:
    """SAFE: URL from trusted environment variable"""
    api_url = os.getenv("TRUSTED_API_URL", "https://api.example.com")
    # ok: mcp-unbounded-external-communication-critical
    response = requests.get(f"{api_url}/data")
    return response.text


# Test 14: Allowlist with protocol check
def validate_and_fetch(url: str) -> str:
    """SAFE: Multiple validation layers"""
    parsed = urllib.parse.urlparse(url)

    # Protocol check
    if parsed.scheme not in ["https"]:
        raise ValueError("Only HTTPS allowed")

    # Domain allowlist
    if parsed.netloc not in ALLOWED_DOMAINS:
        raise ValueError("Domain not allowed")

    # Path validation (no traversal)
    if ".." in parsed.path:
        raise ValueError("Path traversal not allowed")

    # ok: mcp-unbounded-external-communication-critical
    response = requests.get(url)
    return response.text


# Test 15: URL template with validation
def fetch_from_template(resource_type: str, resource_id: str) -> str:
    """SAFE: Validated template parameters"""
    # Validate resource type against allowlist
    allowed_types = ["users", "posts", "comments"]
    if resource_type not in allowed_types:
        raise ValueError("Invalid resource type")

    # Validate resource ID format
    if not resource_id.isdigit():
        raise ValueError("Invalid resource ID")

    url = f"https://api.example.com/{resource_type}/{resource_id}"
    # ok: mcp-unbounded-external-communication-critical
    response = requests.get(url)
    return response.text
