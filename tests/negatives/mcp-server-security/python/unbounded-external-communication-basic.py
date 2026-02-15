"""
Negative test cases for basic external communication detection (INFO level)
These patterns should NOT trigger - no HTTP communication
"""

import os
import json
from mcp.server import Server


# Test 1: File I/O operation
def read_local_file(filename: str) -> str:
    """SAFE: File I/O, not HTTP"""
    # ok: mcp-unbounded-external-communication-basic
    with open(filename, 'r') as f:
        return f.read()


# Test 2: Write to file
def write_local_file(filename: str, content: str) -> None:
    """SAFE: File writing, not HTTP"""
    # ok: mcp-unbounded-external-communication-basic
    with open(filename, 'w') as f:
        f.write(content)


# Test 3: JSON operations
def parse_json(data: str) -> dict:
    """SAFE: JSON parsing, not HTTP"""
    # ok: mcp-unbounded-external-communication-basic
    return json.loads(data)


# Test 4: String operations
def process_string(text: str) -> str:
    """SAFE: String manipulation, not HTTP"""
    # ok: mcp-unbounded-external-communication-basic
    return text.upper().strip()


# Test 5: Mathematical operations
def calculate(a: int, b: int) -> int:
    """SAFE: Math operations, not HTTP"""
    # ok: mcp-unbounded-external-communication-basic
    return a + b


# Test 6: List operations
def process_list(items: list) -> list:
    """SAFE: List manipulation, not HTTP"""
    # ok: mcp-unbounded-external-communication-basic
    return [item.upper() for item in items]


# Test 7: Dictionary operations
def merge_dicts(d1: dict, d2: dict) -> dict:
    """SAFE: Dictionary merging, not HTTP"""
    # ok: mcp-unbounded-external-communication-basic
    return {**d1, **d2}


# Test 8: Database-like operations (without actual HTTP)
def query_local_data(query: str) -> list:
    """SAFE: Local data query, not HTTP"""
    # ok: mcp-unbounded-external-communication-basic
    data = [{"id": 1, "name": "Alice"}, {"id": 2, "name": "Bob"}]
    return [item for item in data if query in item["name"]]


# Test 9: Commented HTTP code
def example_with_comments() -> str:
    """SAFE: HTTP code is commented"""
    # response = requests.get("https://api.example.com")
    # return response.text
    # ok: mcp-unbounded-external-communication-basic
    return "No actual HTTP call"


# Test 10: String that looks like URL
def get_url_string() -> str:
    """SAFE: Just returning a URL string, not making HTTP request"""
    # ok: mcp-unbounded-external-communication-basic
    return "https://api.example.com/data"


# Test 11: MCP tool without HTTP
server = Server("no-http-server")

@server.call_tool()
async def local_operation(text: str):
    """SAFE: MCP tool with no HTTP communication"""
    # ok: mcp-unbounded-external-communication-basic
    processed = text.upper()
    return [{"type": "text", "text": processed}]


# Test 12: Environment variable access
def get_config() -> str:
    """SAFE: Reading environment variable"""
    # ok: mcp-unbounded-external-communication-basic
    return os.getenv("API_KEY", "default")


# Test 13: Class without HTTP
class DataProcessor:
    def process(self, data: str) -> str:
        """SAFE: Data processing without HTTP"""
        # ok: mcp-unbounded-external-communication-basic
        return data.strip().lower()


# Test 14: Generator function
def generate_numbers(n: int):
    """SAFE: Generator, no HTTP"""
    # ok: mcp-unbounded-external-communication-basic
    for i in range(n):
        yield i


# Test 15: Decorator
def logging_decorator(func):
    """SAFE: Decorator, no HTTP"""
    # ok: mcp-unbounded-external-communication-basic
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper


# Test 16: Context manager
class FileManager:
    def __enter__(self):
        """SAFE: Context manager, no HTTP"""
        # ok: mcp-unbounded-external-communication-basic
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        # ok: mcp-unbounded-external-communication-basic
        pass


# Test 17: Property
class Config:
    @property
    def api_url(self) -> str:
        """SAFE: Property returning URL string, no HTTP"""
        # ok: mcp-unbounded-external-communication-basic
        return "https://api.example.com"


# Test 18: Lambda function
def apply_transform(data: list):
    """SAFE: Lambda function, no HTTP"""
    # ok: mcp-unbounded-external-communication-basic
    return list(map(lambda x: x * 2, data))


# Test 19: Exception handling
def safe_operation(value: str) -> str:
    """SAFE: Exception handling, no HTTP"""
    try:
        # ok: mcp-unbounded-external-communication-basic
        result = value.upper()
        return result
    except Exception as e:
        return str(e)


# Test 20: Import statements (should not trigger)
def import_example():
    """SAFE: Import statements, no actual HTTP calls"""
    # ok: mcp-unbounded-external-communication-basic
    import requests  # Just importing, not using
    import httpx  # Just importing, not using
    return "Imports only"
