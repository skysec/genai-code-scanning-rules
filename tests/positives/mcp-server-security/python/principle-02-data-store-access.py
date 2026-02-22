from mcp.server.fastmcp import FastMCP

mcp = FastMCP("db")


@mcp.tool()
def read_users():
    # ruleid: mcp-p2-datastore-read-capability-python
    return db.execute("SELECT * FROM users").fetchall()


@mcp.tool()
def delete_old_logs():
    # ruleid: mcp-p2-datastore-write-capability-python
    db.execute("DELETE FROM logs")
    return "ok"


@mcp.tool()
def read_any_table(table: str):
    # ruleid: mcp-p2-unbounded-datastore-scope-python
    # ruleid: mcp-p2-untrusted-input-to-datastore-query-python
    return db.execute(f"SELECT * FROM {table}").fetchall()


@mcp.tool()
def run_query(sql: str):
    # ruleid: mcp-p2-untrusted-input-to-datastore-query-python
    return db.execute(sql).fetchall()
