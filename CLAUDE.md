# AI Application Security Scanning Rules

This repository contains Semgrep rules for detecting security vulnerabilities and issues in AI applications. The rules help identify security weaknesses, misconfigurations, and dangerous patterns in AI/ML applications that should be reviewed and corrected.

## Repository Structure

```
rules/
├── mcp-server-security/
│   ├── python/           # Python MCP server security rules
│   ├── typescript/       # TypeScript/JavaScript MCP server security rules
│   └── go/               # Go MCP server security rules
tests/
├── positives/
│   └── mcp-server-security/
│       ├── python/
│       ├── typescript/
│       └── go/
└── negatives/
    └── mcp-server-security/
        ├── python/
        ├── typescript/
        └── go/
```

## Rule Organization

Rules are organized by:
- **Security Category**: Type of vulnerability or security issue (e.g., mcp-server-security)
- **Programming Language**: Target language for the rule (Python, TypeScript, Go)
- **Vulnerability Type**: Specific security weakness being detected

## Supported Languages

Initial support includes three major programming languages:
- **Python**: MCP server security rules for Python implementations
- **TypeScript**: MCP server security rules for TypeScript/JavaScript implementations
- **Go**: MCP server security rules for Go implementations

## Rule Structure

Each Semgrep rule consists of:
* **Rule file** (`.yaml`): Contains the Semgrep rule definition with security metadata

### Example Rule Structure
```
rules/mcp-server-security/python/
├── insecure-tool-execution.yaml    # Semgrep rule for detecting insecure tool execution
└── missing-input-validation.yaml   # Semgrep rule for missing input validation
```

## Rule Tests

Each Semgrep rule must have test files located in the test directory:
* **Positive test file** (`.{language}`): Sample code that SHOULD trigger the rule
* **Negative test file** (`.{language}`): Sample code that SHOULD NOT trigger the rule

Tests are organized under the test directory:
- **positives**: Tests with vulnerable code that should be detected
- **negatives**: Tests with safe code that should not trigger false positives
- **Security Category**: Type of vulnerability (e.g., mcp-server-security)
- **Programming Language**: Target language for the test

### Examples of Test Structure
```
tests/positives/mcp-server-security/python/
├── insecure-tool-execution.py    # Vulnerable code example
tests/negatives/mcp-server-security/python/
└── insecure-tool-execution.py    # Safe code example
```

## Security Focus Areas

### MCP Server Security

Rules for detecting security issues in Model Context Protocol (MCP) server implementations:
- **Insecure Tool Execution**: Detection of unsafe command execution patterns
- **Missing Input Validation**: Identification of unvalidated user inputs
- **Improper Authentication**: Detection of weak or missing authentication
- **Insecure Resource Access**: Finding unsafe file or resource access patterns
- **Information Disclosure**: Detection of sensitive data exposure
- **Injection Vulnerabilities**: SQL injection, command injection, prompt injection
- **Missing Authorization Checks**: Detection of missing access control validation
- **Insecure Deserialization**: Unsafe data deserialization patterns
- **Path Traversal**: Detection of directory traversal vulnerabilities
- **Credential Exposure**: Finding hardcoded credentials or secrets

## Testing

All rules include test cases to validate their effectiveness. Tests are executed using the Makefile at the root of the repository.

### Running Tests
```bash
make test              # Run all tests
make test-python       # Run Python-specific tests
make test-typescript   # Run TypeScript-specific tests
make test-go           # Run Go-specific tests
```

## Adding New Rules

When adding new security rules:
1. Research the vulnerability type and review security best practices
2. Analyze real-world examples of the vulnerability in AI applications
3. Create positive test cases (code that SHOULD be flagged)
4. Create negative test cases (safe code that SHOULD NOT be flagged)
5. Place rule files in the appropriate language directory under `rules/{security-category}/`
6. Follow naming convention: `{vulnerability-type}.yaml`
7. Include corresponding test files in both `tests/positives/` and `tests/negatives/`
8. Ensure test cases cover edge cases and common false positives
9. Add test execution to the Makefile if needed

## Rule Metadata

Each security rule includes metadata for:
- **Severity**: Appropriate severity level (ERROR, WARNING, INFO) based on impact
  - ERROR: Critical security vulnerabilities requiring immediate attention
  - WARNING: Moderate security issues that should be reviewed
  - INFO: Security best practices and informational findings
- **Category**: Security category (security, best-practice, etc.)
- **Technology**: AI/GenAI/MCP categorization
- **CWE**: Common Weakness Enumeration identifier when applicable
- **OWASP**: OWASP Top 10 or OWASP AI Security Top 10 mapping when applicable
- **Confidence**: Confidence level in detection accuracy (HIGH, MEDIUM, LOW)
- **References**: Security documentation, advisories, and best practice guides
- **Impact**: Description of the potential security impact
- **Likelihood**: Likelihood of exploitation

## Rule Quality Standards

All security rules must meet the following standards:
- **Accuracy**: Minimize false positives while maintaining detection coverage
- **Actionability**: Provide clear remediation guidance in the message
- **Performance**: Optimize pattern matching for fast scanning
- **Documentation**: Include detailed descriptions and examples
- **Testing**: Comprehensive positive and negative test coverage
