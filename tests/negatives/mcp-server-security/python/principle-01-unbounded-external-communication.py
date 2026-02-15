from mcp.server.fastmcp import FastMCP
import requests

mcp = FastMCP("demo")


def helper(url: str) -> str:
    # ok: mcp-p1-external-communication-capability-python
    # ok: mcp-p1-unbounded-external-destination-python
    # ok: mcp-p1-remote-content-to-model-context-python
    return requests.get(url, timeout=3).text


@mcp.tool()
def no_network(name: str) -> str:
    # ok: mcp-p1-external-communication-capability-python
    # ok: mcp-p1-unbounded-external-destination-python
    # ok: mcp-p1-remote-content-to-model-context-python
    return f"hello {name}"
