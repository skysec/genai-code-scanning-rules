# Principle 1 Design: Unbounded External Communication

## Goal
Design Semgrep rules that deterministically identify MCP servers/tools that match **Principle 1 — Unbounded External Communication** from `.context/MCPServer.md`.

Principle 1 applies when a tool can communicate with external, untrusted, or user/LLM-chosen endpoints. That includes outbound requests (exfiltration risk) and inbound remote content that can carry prompt injection payloads.

## Deterministic Detection Model
Use a three-rule model per language (Python, TypeScript, Go):

1. `capability` rule (pattern mode): detects that an MCP tool performs external communication at all.
2. `unbounded-destination` rule (taint mode): detects user/LLM-controlled data flowing into destination fields (URL/host/webhook/API target).
3. `remote-content-to-model-context` rule (taint mode): detects remote response content flowing back into model-facing output without a sanitizer step.

This gives deterministic and explainable outcomes:
- Rule 1 answers: "Does this tool have external communication capability?"
- Rule 2 answers: "Can endpoint selection be controlled at runtime by untrusted input?"
- Rule 3 answers: "Can attacker-controlled remote content be relayed into model context?"

## Rule Architecture

### 1) Capability Rule (Pattern)
**Purpose:** classify tool into Principle 1 if any external comm primitive is used in MCP tool handlers.

**Scope anchor (MCP tool handlers):**
- Python: `@mcp.tool()` decorated functions.
- TypeScript: `server.registerTool(..., async (...) => {...})` handlers.
- Go: `mcp.AddTool(...)` / `server.AddTool(...)` handlers.

**Network sink catalog (initial deterministic set):**
- Python: `requests.$METHOD(...)`, `httpx.$METHOD(...)`, `urllib.request.urlopen(...)`, `aiohttp.ClientSession().$METHOD(...)`, `socket.create_connection(...)`, `smtplib.SMTP(...).sendmail(...)`.
- TypeScript: `fetch(...)`, `axios.$METHOD(...)`, `http.request(...)`, `https.request(...)`, `new WebSocket(...)`, `transporter.sendMail(...)`.
- Go: `http.Get(...)`, `http.Post(...)`, `http.NewRequest(...)` + `client.Do(...)`, `net.Dial(...)`, `smtp.SendMail(...)`.

**Expected severity:** `INFO` or `WARNING` (capability classification).

### 2) Unbounded Destination Rule (Taint)
**Purpose:** detect endpoint control by untrusted input.

**Sources (MCP/untrusted):**
- Tool arguments (function params in tool handlers, request argument maps, handler input objects).
- Request/query/body params when a tool bridges HTTP input.
- Explicitly mark LLM-generated parameters as untrusted by default in MCP tool handlers.

**Sinks (destination metavariable focus):**
- URL/host arguments in HTTP client calls.
- Host/port arguments in socket/network dial APIs.
- Webhook/email destination arguments (`to`, `host`, target URL).

**Sanitizers (must be explicit and narrow):**
- Allowlist checks on hostname/domain against constant set.
- Scheme restrictions (`https` only).
- Internal IP / localhost rejection.
- Canonicalization + post-parse validation.

**Expected severity:** `WARNING` or `ERROR` (high-confidence unbounded external comm).

### 3) Remote Content to Model Context Rule (Taint)
**Purpose:** detect indirect prompt injection channel.

**Sources (remote content):**
- Python: `response.text`, `response.content`, `response.json()`.
- TypeScript: `await response.text()`, `await response.json()`, webhook payload bodies.
- Go: `io.ReadAll(resp.Body)`, decoded JSON from remote response.

**Sinks (model-facing outputs):**
- Tool return content fields sent to model context.
- LLM prompt/message construction APIs.
- Template/render functions that produce model-consumed text.

**Sanitizers:**
- Explicit content sanitization/normalization functions (for example, stripping instruction-like blocks, enforcing schema extraction).

**Expected severity:** `WARNING` (can be `ERROR` when directly returned unsanitized from remote source).

## Minimizing False Positives (Deterministic Constraints)

1. Restrict matching to MCP tool handler scopes to avoid flagging unrelated app code.
2. Use taint mode for source-to-sink paths instead of broad regex matching.
3. Treat constant, hardcoded destinations as capability findings, not unbounded-destination findings.
4. Require clear sanitizer patterns to suppress alerts.
5. Start with high-confidence sink APIs only; expand incrementally after tests.

## Proposed Rule IDs (V1)

- `mcp-p1-external-communication-capability-python`
- `mcp-p1-unbounded-external-destination-python`
- `mcp-p1-remote-content-to-model-context-python`
- `mcp-p1-external-communication-capability-typescript`
- `mcp-p1-unbounded-external-destination-typescript`
- `mcp-p1-remote-content-to-model-context-typescript`
- `mcp-p1-external-communication-capability-go`
- `mcp-p1-unbounded-external-destination-go`
- `mcp-p1-remote-content-to-model-context-go`

## Code Examples to Guide Rule Design

### Python: vulnerable (unbounded + inbound relay)
```python
from mcp.server.fastmcp import FastMCP
import requests

mcp = FastMCP("demo")

@mcp.tool()
def fetch_any(url: str) -> str:
    resp = requests.get(url, timeout=10)
    return resp.text
```

### Python: safer (bounded destination + sanitizer)
```python
from urllib.parse import urlparse

ALLOWED_HOSTS = {"api.github.com"}

def allowlisted_https(url: str) -> bool:
    parsed = urlparse(url)
    return parsed.scheme == "https" and parsed.hostname in ALLOWED_HOSTS

def sanitize_remote_text(s: str) -> str:
    return s[:4000]
```

### TypeScript: vulnerable (LLM/user-controlled destination)
```ts
server.registerTool(
  "proxy_url",
  { inputSchema: { url: z.string().url() } },
  async ({ url }) => {
    const r = await fetch(url);
    return { content: [{ type: "text", text: await r.text() }] };
  }
);
```

### Go: vulnerable (unbounded HTTP target)
```go
mcp.AddTool(server, tool, func(ctx context.Context, req mcp.CallToolRequest) (*mcp.CallToolResult, error) {
    url := req.Params.Arguments["url"].(string)
    resp, err := http.Get(url)
    if err != nil { return nil, err }
    defer resp.Body.Close()
    body, _ := io.ReadAll(resp.Body)
    return mcp.NewToolResultText(string(body)), nil
})
```

## Test Strategy for Rule Implementation

1. Build positive/negative tests per language before writing each rule.
2. Include endpoint construction variants:
- direct variable (`fetch(url)`)
- string interpolation (`fetch(`${base}/${path}`)`)
- helper wrappers (`client.get(target)`)
3. Include safe cases:
- constant allowlisted domains
- validated hostnames via sanitizer functions
- remote content sanitized before return.
4. Run `semgrep --test` and require full pass before expanding sink catalogs.

## External References

- MCP principle text in this repo: `.context/MCPServer.md`
- MCP Tools concept and handler patterns: https://modelcontextprotocol.io/docs/learn/server-concepts
- MCP server implementation examples (Python/TypeScript): https://modelcontextprotocol.io/docs/develop/build-server
- MCP security best practices (Confused Deputy, SSRF): https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices
- Semgrep rule syntax: https://semgrep.dev/docs/writing-rules/rule-syntax
- Semgrep pattern syntax: https://semgrep.dev/docs/writing-rules/pattern-syntax
- Semgrep testing rules: https://semgrep.dev/docs/writing-rules/testing-rules
- Semgrep docs index: https://github.com/semgrep/semgrep-docs/tree/main/docs/writing-rules/
- Trail of Bits Semgrep advanced testing guidance: https://appsec.guide/docs/static-analysis/semgrep/advanced/
- OWASP SSRF prevention guidance: https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html
- OWASP LLM prompt injection prevention guidance: https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html
- CWE-918 (SSRF): https://cwe.mitre.org/data/definitions/918.html
- Python URL handling primitives: https://docs.python.org/3/library/urllib.request.html
- Node.js global `fetch`: https://nodejs.org/docs/latest/api/globals.html#fetch
- Go `net/http` client primitives: https://pkg.go.dev/net/http
