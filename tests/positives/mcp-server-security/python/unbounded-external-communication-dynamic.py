"""
Positive test cases for dynamic URL construction (WARNING level)
These patterns SHOULD be detected - URLs are constructed dynamically
"""

import requests
from mcp.server import Server


# Test 1: String concatenation
def fetch_concatenated(domain: str) -> str:
    """WARNING: URL built with string concatenation"""
    # ruleid: mcp-unbounded-external-communication-dynamic
    url = "https://" + domain + "/api/data"
    response = requests.get(url)
    return response.text


# Test 2: f-string formatting
def fetch_formatted(host: str, path: str) -> str:
    """WARNING: URL built with f-string"""
    # ruleid: mcp-unbounded-external-communication-dynamic
    url = f"https://{host}/{path}"
    response = requests.get(url)
    return response.text


# Test 3: String format method
def fetch_format_method(domain: str, endpoint: str) -> str:
    """WARNING: URL built with .format()"""
    # ruleid: mcp-unbounded-external-communication-dynamic
    url = "https://{}/api/{}".format(domain, endpoint)
    response = requests.get(url)
    return response.text


# Test 4: % formatting
def fetch_percent_format(host: str) -> str:
    """WARNING: URL built with % formatting"""
    # ruleid: mcp-unbounded-external-communication-dynamic
    url = "https://%s/data" % host
    response = requests.get(url)
    return response.text


# Test 5: Join method
def fetch_joined(parts: list) -> str:
    """WARNING: URL built with join"""
    # ruleid: mcp-unbounded-external-communication-dynamic
    url = "/".join(parts)
    response = requests.get(url)
    return response.text


# Test 6: Dynamic scheme
def fetch_dynamic_scheme(scheme: str, host: str) -> str:
    """WARNING: Scheme is dynamic"""
    # ruleid: mcp-unbounded-external-communication-dynamic
    url = f"{scheme}://{host}/data"
    response = requests.get(url)
    return response.text


# Test 7: Partial validation (scheme check only)
def fetch_scheme_checked(url_input: str) -> str:
    """WARNING: Only scheme is validated, not domain"""
    # ruleid: mcp-unbounded-external-communication-dynamic
    if url_input.startswith("https://"):
        response = requests.get(url_input)
        return response.text
    return "Invalid scheme"


# Test 8: Template with variables
def fetch_template(subdomain: str, path: str) -> str:
    """WARNING: URL template with variable substitution"""
    # ruleid: mcp-unbounded-external-communication-dynamic
    base = "https://{}.example.com"
    url = base.format(subdomain) + "/" + path
    response = requests.get(url)
    return response.text


# Test 9: Multiple concatenations
def build_complex_url(proto: str, host: str, port: str, path: str) -> str:
    """WARNING: Complex URL construction"""
    # ruleid: mcp-unbounded-external-communication-dynamic
    url = proto + "://" + host + ":" + port + "/" + path
    response = requests.get(url)
    return response.text


# Test 10: URL from configuration without full validation
def fetch_from_config(config: dict) -> str:
    """WARNING: URL from config dict"""
    # ruleid: mcp-unbounded-external-communication-dynamic
    url = f"{config['protocol']}://{config['host']}/{config['path']}"
    response = requests.get(url)
    return response.text


# Test 11: Query string construction
def fetch_with_query(base: str, params: dict) -> str:
    """WARNING: Dynamic query string construction"""
    # ruleid: mcp-unbounded-external-communication-dynamic
    query = "&".join([f"{k}={v}" for k, v in params.items()])
    url = base + "?" + query
    response = requests.get(url)
    return response.text


# Test 12: MCP tool with dynamic URL construction
server = Server("dynamic-server")

@server.call_tool()
async def fetch_dynamic(host: str, endpoint: str):
    """WARNING: MCP tool with dynamic URL construction"""
    # ruleid: mcp-unbounded-external-communication-dynamic
    url = f"https://{host}/api/{endpoint}"
    response = requests.get(url)
    return [{"type": "text", "text": response.text}]


# Test 13: URL builder class
class URLBuilder:
    def __init__(self, base_domain: str):
        self.base_domain = base_domain

    def build(self, path: str) -> str:
        """WARNING: Dynamic URL building"""
        # ruleid: mcp-unbounded-external-communication-dynamic
        return f"https://{self.base_domain}/{path}"

def fetch_from_builder(domain: str, path: str) -> str:
    builder = URLBuilder(domain)
    url = builder.build(path)
    response = requests.get(url)
    return response.text


# Test 14: Conditional URL construction
def fetch_conditional(use_ssl: bool, host: str) -> str:
    """WARNING: Conditional URL construction"""
    # ruleid: mcp-unbounded-external-communication-dynamic
    scheme = "https" if use_ssl else "http"
    url = f"{scheme}://{host}/data"
    response = requests.get(url)
    return response.text


# Test 15: URL with port number
def fetch_with_port(host: str, port: int, path: str) -> str:
    """WARNING: URL with dynamic port"""
    # ruleid: mcp-unbounded-external-communication-dynamic
    url = f"https://{host}:{port}/{path}"
    response = requests.get(url)
    return response.text
