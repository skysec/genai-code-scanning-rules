from mcp.server.fastmcp import FastMCP
import requests

mcp = FastMCP("demo")


@mcp.tool()
def fixed_ping() -> int:
    # ruleid: mcp-p1-external-communication-capability-python
    resp = requests.get("https://example.com", timeout=3)
    return resp.status_code


@mcp.tool()
def fetch_dynamic(url: str) -> int:
    # ruleid: mcp-p1-external-communication-capability-python
    # ruleid: mcp-p1-unbounded-external-destination-python
    resp = requests.get(url, timeout=3)
    return resp.status_code


@mcp.tool()
def proxy_remote() -> str:
    resp = requests.get("https://example.com", timeout=3)
    # ruleid: mcp-p1-remote-content-to-model-context-python
    return resp.text
