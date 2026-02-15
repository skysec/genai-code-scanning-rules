"""
Negative test cases for dynamic URL construction (WARNING level)
These safe patterns should NOT trigger the WARNING level rule
"""

import requests


# Test 1: Fully hardcoded URL (no dynamic construction)
def fetch_static() -> str:
    """SAFE: Completely static URL"""
    # ok: mcp-unbounded-external-communication-dynamic
    url = "https://api.example.com/data"
    response = requests.get(url)
    return response.text


# Test 2: Resource ID appended to trusted base
def fetch_resource(resource_id: int) -> str:
    """SAFE: Only numeric ID is dynamic, base URL is static"""
    # ok: mcp-unbounded-external-communication-dynamic
    url = f"https://api.example.com/resources/{resource_id}"
    response = requests.get(url)
    return response.text


# Test 3: Path-only dynamic construction
def fetch_path(path_segment: str) -> str:
    """SAFE: Only path segment is dynamic, domain is static"""
    # Validate path segment
    if not path_segment.isalnum():
        raise ValueError("Invalid path")
    # ok: mcp-unbounded-external-communication-dynamic
    url = f"https://api.example.com/{path_segment}"
    response = requests.get(url)
    return response.text


# Test 4: Query parameters (params dict is safe)
def fetch_with_params(search_term: str) -> str:
    """SAFE: Using params dict for query parameters"""
    # ok: mcp-unbounded-external-communication-dynamic
    response = requests.get("https://api.example.com/search", params={"q": search_term})
    return response.text


# Test 5: Multiple static URLs
def fetch_multiple() -> dict:
    """SAFE: All URLs are static"""
    # ok: mcp-unbounded-external-communication-dynamic
    users = requests.get("https://api.example.com/users")
    # ok: mcp-unbounded-external-communication-dynamic
    posts = requests.get("https://api.example.com/posts")
    return {"users": users.json(), "posts": posts.json()}


# Test 6: String variable holding static URL
def fetch_from_variable() -> str:
    """SAFE: Variable holds static URL"""
    # ok: mcp-unbounded-external-communication-dynamic
    api_endpoint = "https://api.example.com/data"
    response = requests.get(api_endpoint)
    return response.text


# Test 7: Constant URL
API_URL = "https://api.example.com"

def fetch_from_constant() -> str:
    """SAFE: URL from module-level constant"""
    # ok: mcp-unbounded-external-communication-dynamic
    response = requests.get(f"{API_URL}/data")
    return response.text


# Test 8: Non-HTTP string concatenation
def build_file_path(directory: str, filename: str) -> str:
    """SAFE: File path construction, not URL"""
    # ok: mcp-unbounded-external-communication-dynamic
    path = directory + "/" + filename
    with open(path, 'r') as f:
        return f.read()


# Test 9: f-string with only static parts
def fetch_static_fstring() -> str:
    """SAFE: f-string with no variables"""
    # ok: mcp-unbounded-external-communication-dynamic
    url = f"https://api.example.com/data"
    response = requests.get(url)
    return response.text


# Test 10: Template with hardcoded values
def fetch_template() -> str:
    """SAFE: Template with hardcoded substitution"""
    # ok: mcp-unbounded-external-communication-dynamic
    url = "https://{}/data".format("api.example.com")
    response = requests.get(url)
    return response.text


# Test 11: URL in function default argument
def fetch_with_default(url: str = "https://api.example.com/data") -> str:
    """SAFE: URL has static default"""
    # ok: mcp-unbounded-external-communication-dynamic
    response = requests.get(url)
    return response.text


# Test 12: Validated dynamic construction
ALLOWED_SUBDOMAINS = ["api", "data", "cdn"]

def fetch_subdomain(subdomain: str) -> str:
    """SAFE: Subdomain validated before use"""
    if subdomain not in ALLOWED_SUBDOMAINS:
        raise ValueError("Invalid subdomain")
    # ok: mcp-unbounded-external-communication-dynamic
    url = f"https://{subdomain}.example.com/data"
    response = requests.get(url)
    return response.text


# Test 13: Config with static fallback
def fetch_with_config_fallback(config: dict = None) -> str:
    """SAFE: Config with static fallback"""
    # ok: mcp-unbounded-external-communication-dynamic
    url = config.get("api_url") if config else "https://api.example.com/data"
    response = requests.get(url)
    return response.text


# Test 14: String in comment (should never trigger)
def example_commented() -> str:
    """SAFE: Dynamic URL is in comment"""
    # url = f"https://{domain}/data"
    # ok: mcp-unbounded-external-communication-dynamic
    response = requests.get("https://api.example.com/data")
    return response.text


# Test 15: Print statement with f-string (not HTTP)
def log_url(host: str) -> None:
    """SAFE: f-string used for logging, not HTTP"""
    # ok: mcp-unbounded-external-communication-dynamic
    message = f"Connecting to {host}"
    print(message)
