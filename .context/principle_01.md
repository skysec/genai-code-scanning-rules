# Principle 1 — Unbounded External Communication

## Principle Definition

> A tool is high-risk if it can initiate or receive communication with external, untrusted, or user/LLM-determined endpoints. This includes web requests, email, messaging, webhooks, and arbitrary API calls. The risk is bidirectional: outbound exfiltration of context or sensitive data, and inbound prompt injection from attacker-controlled content.

## Security Risk Analysis

### Primary Threats

1. **Data Exfiltration**: MCP tools that make HTTP requests to LLM/user-controlled URLs can leak sensitive context, credentials, or proprietary data to attacker-controlled endpoints.

2. **Prompt Injection via External Content**: Tools that fetch external content and return it to the LLM can introduce attacker-controlled prompts, enabling indirect prompt injection attacks.

3. **Server-Side Request Forgery (SSRF)**: Unrestricted external communication can be abused to scan internal networks, access cloud metadata services, or bypass network segmentation.

4. **Credential Theft**: Tools with HTTP capabilities can exfiltrate API keys, tokens, and credentials embedded in the conversation context.

5. **Data Manipulation**: External endpoints controlled by attackers can return malicious data that influences LLM behavior or downstream application logic.

### Risk Factors

Based on the assessment modifiers:

- **Scope**: Is the tool restricted to allowlisted destinations, or can it contact arbitrary URLs?
- **Mutability**: Can the tool only read (GET), or also create/modify data (POST/PUT/DELETE)?
- **Input Trust**: Are URLs hardcoded and trusted, or derived from LLM-generated/user-supplied input?
- **Sandboxing**: Does the tool validate responses and sanitize content before returning to the LLM?
- **Credential Privilege**: Does the tool include authentication headers that could be exposed?

## Detection Strategy

### Three-Tier Detection Approach

We'll implement rules at three severity levels:

#### Tier 1: INFO - Basic External Communication Detection
**Purpose**: Inventory all MCP tools that perform external HTTP communication.

**Detection**: Pattern matching for HTTP client library usage in MCP tool implementations.

**Examples**:
- Any use of `requests`, `fetch`, `axios`, `http.Client`
- Even with hardcoded URLs to trusted domains

**Severity**: INFO
**Message**: "This MCP tool performs external HTTP communication. Review to ensure appropriate security controls are in place."

#### Tier 2: WARNING - Dynamic URL Construction
**Purpose**: Flag tools where URLs are constructed dynamically, even if partially validated.

**Detection**: Pattern matching for:
- String concatenation/interpolation to build URLs
- URL parameters from variables
- Partial URL validation (e.g., scheme check only)

**Severity**: WARNING
**Message**: "This MCP tool constructs URLs dynamically. Ensure URLs are validated against an allowlist and inputs are sanitized."

#### Tier 3: ERROR - Unbounded External Communication
**Purpose**: Detect high-risk patterns where tool parameters flow directly into HTTP requests without validation.

**Detection**: Taint analysis tracking data flow from:
- **Sources**: MCP tool function parameters, request arguments, LLM inputs
- **Sinks**: HTTP client calls (GET, POST, etc.), email sending, webhook triggers

**Severity**: ERROR
**Message**: "CRITICAL: This MCP tool accepts URLs from LLM/user input without validation, enabling SSRF and data exfiltration attacks."

## Technical Implementation

### Semgrep Taint Mode Analysis

Based on research, we'll use [Semgrep's taint analysis](https://semgrep.dev/docs/writing-rules/data-flow/taint-mode/overview) to track untrusted data flow.

#### Taint Mode Structure

```yaml
rules:
  - id: mcp-unbounded-external-communication
    mode: taint
    pattern-sources:
      # MCP tool parameters (user/LLM input)
      - pattern: |
          def $TOOL(..., $PARAM, ...):
            ...
    pattern-sinks:
      # HTTP client calls
      - pattern: requests.get($URL, ...)
      - pattern: requests.post($URL, ...)
    pattern-sanitizers:
      # URL validation functions
      - pattern: validate_url(...)
      - pattern: is_allowed_domain(...)
    message: "Unbounded external communication detected"
    languages:
      - python
    severity: ERROR
```

### Language-Specific Detection Patterns

#### Python

**Libraries to detect**:
- `requests` - HTTP library (GET, POST, PUT, DELETE, PATCH, HEAD, OPTIONS)
- `urllib.request` - Standard library HTTP
- `httpx` - Modern async HTTP client
- `aiohttp` - Async HTTP framework
- `http.client` - Low-level HTTP
- `smtplib` - Email sending
- `websocket` - WebSocket connections

**Example vulnerable pattern**:
```python
from mcp.server import Server
import requests

@server.tool()
def fetch_data(url: str) -> str:
    """Fetch data from a URL"""
    # VULNERABLE: URL from LLM input used directly
    response = requests.get(url)
    return response.text
```

**Example safe pattern**:
```python
ALLOWED_DOMAINS = ["api.example.com", "trusted-service.com"]

@server.tool()
def fetch_data(url: str) -> str:
    """Fetch data from a URL"""
    parsed = urllib.parse.urlparse(url)
    if parsed.netloc not in ALLOWED_DOMAINS:
        raise ValueError("Domain not in allowlist")
    response = requests.get(url)
    return response.text
```

#### TypeScript/JavaScript

**Libraries to detect**:
- `fetch` - Modern browser/Node.js HTTP API
- `axios` - Popular HTTP client
- `node-fetch` - Node.js fetch polyfill
- `request` - Classic HTTP library (deprecated but still used)
- `got` - Simplified HTTP requests
- `http`/`https` - Node.js standard library
- `nodemailer` - Email sending
- `ws` - WebSocket library

**Example vulnerable pattern**:
```typescript
import { Server } from "@modelcontextprotocol/sdk/server";
import axios from "axios";

server.setRequestHandler(ToolRequestSchema, async (request) => {
  if (request.params.name === "fetch_data") {
    // VULNERABLE: URL from LLM input used directly
    const url = request.params.arguments.url;
    const response = await axios.get(url);
    return { content: [{ type: "text", text: response.data }] };
  }
});
```

**Example safe pattern**:
```typescript
const ALLOWED_DOMAINS = ["api.example.com", "trusted-service.com"];

function isAllowedUrl(url: string): boolean {
  const parsed = new URL(url);
  return ALLOWED_DOMAINS.includes(parsed.hostname);
}

server.setRequestHandler(ToolRequestSchema, async (request) => {
  if (request.params.name === "fetch_data") {
    const url = request.params.arguments.url;
    if (!isAllowedUrl(url)) {
      throw new Error("Domain not in allowlist");
    }
    const response = await axios.get(url);
    return { content: [{ type: "text", text: response.data }] };
  }
});
```

#### Go

**Libraries to detect**:
- `net/http` - Standard library HTTP client
- `github.com/go-resty/resty` - HTTP client
- `github.com/valyala/fasthttp` - Fast HTTP
- Email libraries
- WebSocket libraries

**Example vulnerable pattern**:
```go
func (s *Server) HandleToolCall(ctx context.Context, params ToolParams) (*ToolResult, error) {
    if params.Name == "fetch_data" {
        url := params.Arguments["url"].(string)
        // VULNERABLE: URL from LLM input used directly
        resp, err := http.Get(url)
        if err != nil {
            return nil, err
        }
        defer resp.Body.Close()
        body, _ := io.ReadAll(resp.Body)
        return &ToolResult{Content: string(body)}, nil
    }
    return nil, fmt.Errorf("unknown tool")
}
```

**Example safe pattern**:
```go
var allowedDomains = map[string]bool{
    "api.example.com": true,
    "trusted-service.com": true,
}

func isAllowedURL(urlStr string) error {
    u, err := url.Parse(urlStr)
    if err != nil {
        return err
    }
    if !allowedDomains[u.Hostname()] {
        return fmt.Errorf("domain not in allowlist")
    }
    return nil
}
```

## Real-World MCP Server Examples

Based on research, several public MCP servers demonstrate this pattern:

1. **[fetch-mcp](https://github.com/zcaceres/fetch-mcp)** - Flexible HTTP fetching server
2. **[docs-fetch-mcp](https://github.com/wolfyy970/docs-fetch-mcp)** - Uses axios with recursive exploration
3. **[Official fetch server](https://github.com/modelcontextprotocol/servers/tree/main/src/fetch)** - Fetches URLs and extracts markdown
4. **[mcp-server-fetch](https://github.com/MaartenSmeets/mcp-server-fetch)** - Fetches information based on URL

These servers accept URLs as parameters and make HTTP requests, making them candidates for Principle 1 detection.

## Rule Design

### Rule Organization

```
rules/mcp-server-security/
├── python/
│   ├── unbounded-external-communication-critical.yaml     # Taint mode, ERROR
│   ├── unbounded-external-communication-dynamic.yaml      # Pattern mode, WARNING
│   └── unbounded-external-communication-basic.yaml        # Pattern mode, INFO
├── typescript/
│   ├── unbounded-external-communication-critical.yaml
│   ├── unbounded-external-communication-dynamic.yaml
│   └── unbounded-external-communication-basic.yaml
└── go/
    ├── unbounded-external-communication-critical.yaml
    ├── unbounded-external-communication-dynamic.yaml
    └── unbounded-external-communication-basic.yaml
```

### Test Case Organization

```
tests/
├── positives/mcp-server-security/
│   ├── python/
│   │   ├── unbounded-external-communication-critical.py      # Should trigger ERROR
│   │   ├── unbounded-external-communication-dynamic.py       # Should trigger WARNING
│   │   └── unbounded-external-communication-basic.py         # Should trigger INFO
│   ├── typescript/
│   │   ├── unbounded-external-communication-critical.ts
│   │   ├── unbounded-external-communication-dynamic.ts
│   │   └── unbounded-external-communication-basic.ts
│   └── go/
│       ├── unbounded-external-communication-critical.go
│       ├── unbounded-external-communication-dynamic.go
│       └── unbounded-external-communication-basic.go
└── negatives/mcp-server-security/
    ├── python/
    │   ├── unbounded-external-communication-critical.py      # Should NOT trigger (safe patterns)
    │   ├── unbounded-external-communication-dynamic.py
    │   └── unbounded-external-communication-basic.py
    ├── typescript/
    │   ├── unbounded-external-communication-critical.ts
    │   ├── unbounded-external-communication-dynamic.ts
    │   └── unbounded-external-communication-basic.ts
    └── go/
        ├── unbounded-external-communication-critical.go
        ├── unbounded-external-communication-dynamic.go
        └── unbounded-external-communication-basic.go
```

## Rule Metadata Template

Each rule will include:

```yaml
metadata:
  category: security
  technology:
    - mcp
    - genai
  cwe:
    - "CWE-918: Server-Side Request Forgery (SSRF)"
    - "CWE-441: Unintended Proxy or Intermediary"
  owasp:
    - "A10:2021 - Server-Side Request Forgery (SSRF)"
  confidence: HIGH
  impact: HIGH
  likelihood: HIGH
  references:
    - https://modelcontextprotocol.io/specification/draft/basic/security_best_practices
    - https://owasp.org/www-community/attacks/Server_Side_Request_Forgery
    - https://www.redhat.com/en/blog/model-context-protocol-mcp-understanding-security-risks-and-controls
    - https://www.paloaltonetworks.com/blog/cloud-security/model-context-protocol-mcp-a-security-overview/
    - https://semgrep.dev/docs/learn/vulnerabilities/server-side-request-forgery
```

## Implementation Approach

### Phase 1: Critical Detection (ERROR level)
Start with taint mode rules for Python, TypeScript, and Go that detect:
- Tool parameters flowing directly into HTTP calls
- No URL validation or sanitization

### Phase 2: Dynamic URL Detection (WARNING level)
Add pattern mode rules that detect:
- URL string concatenation/interpolation
- Partial validation (missing allowlist checks)

### Phase 3: Comprehensive Coverage (INFO level)
Add basic pattern rules that detect:
- Any HTTP client usage in MCP tools
- Build inventory for security review

## Testing Strategy

### Positive Test Cases
Each positive test file should include:
1. **Direct parameter to HTTP call**: URL from tool parameter used in requests
2. **String interpolation**: f-string/template literal URL construction
3. **Variable indirection**: URL stored in variable, then used
4. **Method variations**: GET, POST, PUT, DELETE
5. **Library variations**: Different HTTP clients (requests, axios, etc.)

### Negative Test Cases
Each negative test file should include:
1. **Hardcoded URLs**: Static, trusted URLs
2. **Allowlist validation**: Proper domain/URL validation
3. **URL sanitization**: Input cleaning before use
4. **Non-HTTP operations**: File I/O, local operations (should not trigger)
5. **Commented code**: HTTP calls in comments (should not trigger)

## Known Challenges and Limitations

### 1. Sanitizer Detection
**Challenge**: Identifying all valid URL validation patterns across codebases.

**Solution**:
- Define common sanitizer patterns
- Use `pattern-sanitizers` in taint mode
- Provide examples of safe validation in documentation

### 2. Indirect Data Flow
**Challenge**: Parameters passed through multiple function calls before reaching HTTP sink.

**Solution**:
- Rely on Semgrep's cross-function taint tracking
- Use cross-file analysis where needed
- Document limitations

### 3. Dynamic Import/Reflection
**Challenge**: HTTP clients loaded dynamically or via reflection.

**Solution**:
- Focus on common, statically-analyzable patterns
- Document this as a known limitation
- Recommend runtime monitoring as complementary control

### 4. False Negatives
**Challenge**: Custom HTTP client wrappers or internal libraries.

**Solution**:
- Provide patterns for common wrappers
- Make rules extensible for custom additions
- Document customization approach

### 5. False Positives
**Challenge**: Legitimate use cases with proper validation that don't match sanitizer patterns.

**Solution**:
- Use `# nosem` comments for confirmed false positives
- Iterate on sanitizer patterns based on feedback
- Provide clear remediation guidance

## Success Criteria

A successful implementation should:

1. **Detect critical vulnerabilities** with high accuracy (>95% true positive rate)
2. **Minimize false positives** to avoid alert fatigue
3. **Provide actionable remediation** guidance in messages
4. **Cover all three major languages** (Python, TypeScript, Go)
5. **Include comprehensive tests** (positive and negative cases)
6. **Execute quickly** (<1 second per file)
7. **Integrate into CI/CD** workflows easily

## External References

### Semgrep Resources
- [Taint Analysis Overview](https://semgrep.dev/docs/writing-rules/data-flow/taint-mode/overview)
- [Advanced Taint Analysis Techniques](https://semgrep.dev/docs/writing-rules/data-flow/taint-mode/advanced)
- [SSRF Detection Guide](https://semgrep.dev/docs/learn/vulnerabilities/server-side-request-forgery)
- [Demystifying Taint Mode](https://semgrep.dev/blog/2022/demystifying-taint-mode/)
- [JavaScript Vulnerability Detection Deep Dive](https://semgrep.dev/blog/2025/a-technical-deep-dive-into-semgreps-javascript-vulnerability-detection/)

### SSRF and Security Resources
- [OWASP SSRF Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)
- [OWASP Top 10 - SSRF](https://owasp.org/Top10/2021/A10_2021-Server-Side_Request_Forgery_(SSRF)/)
- [SSRF Testing Guide (Medium)](https://medium.com/@zoningxtr/how-to-perform-static-testing-for-ssrf-vulnerabilities-detecting-insecure-code-with-semgrep-27aa1c0d01a7)

### MCP Security Resources
- [MCP Security Best Practices](https://modelcontextprotocol.io/specification/draft/basic/security_best_practices)
- [MCP Security Overview - Red Hat](https://www.redhat.com/en/blog/model-context-protocol-mcp-understanding-security-risks-and-controls)
- [MCP Security Analysis - Palo Alto Networks](https://www.paloaltonetworks.com/blog/cloud-security/model-context-protocol-mcp-a-security-overview/)

### MCP Server Examples
- [Official MCP Servers Repository](https://github.com/modelcontextprotocol/servers)
- [fetch-mcp](https://github.com/zcaceres/fetch-mcp)
- [docs-fetch-mcp](https://github.com/wolfyy970/docs-fetch-mcp)
- [MCP Streamable HTTP Examples](https://github.com/invariantlabs-ai/mcp-streamable-http)

### Semgrep Rule Examples
- [Semgrep Registry - SSRF Rules](https://registry.semgrep.dev/rule)
- [Python SSRF Detection](https://github.com/imfht/my-semgrep-rules/blob/master/ssrf-requests.yaml)
- [Node.js SSRF Detection](https://github.com/imfht/my-semgrep-rules/blob/master/ssrf_node.yaml)

## Next Steps

1. **Create directory structure** for rules and tests
2. **Start with Python** - implement all three tier rules
3. **Write comprehensive test cases** for Python
4. **Validate with real MCP servers** from GitHub
5. **Iterate and refine** based on test results
6. **Expand to TypeScript** using same approach
7. **Expand to Go** using same approach
8. **Document usage** and customization guide
9. **Create Makefile targets** for testing
10. **Integrate into CI/CD** pipelines
