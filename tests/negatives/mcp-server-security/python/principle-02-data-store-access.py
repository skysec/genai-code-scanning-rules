from mcp.server.fastmcp import FastMCP

mcp = FastMCP("db")


def helper(sql: str):
    # ok: mcp-p2-datastore-read-capability-python
    # ok: mcp-p2-datastore-write-capability-python
    # ok: mcp-p2-unbounded-datastore-scope-python
    # ok: mcp-p2-untrusted-input-to-datastore-query-python
    return db.execute(sql)


@mcp.tool()
def read_user(user_id: str):
    # ruleid: mcp-p2-datastore-read-capability-python
    # ok: mcp-p2-datastore-write-capability-python
    # ok: mcp-p2-unbounded-datastore-scope-python
    # ok: mcp-p2-untrusted-input-to-datastore-query-python
    return db.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchall()


@mcp.tool()
def local_only(name: str):
    # ok: mcp-p2-datastore-read-capability-python
    # ok: mcp-p2-datastore-write-capability-python
    # ok: mcp-p2-unbounded-datastore-scope-python
    # ok: mcp-p2-untrusted-input-to-datastore-query-python
    return f"hello {name}"
