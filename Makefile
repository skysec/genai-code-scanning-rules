.PHONY: test test-python test-typescript test-go test-python-critical test-python-dynamic test-python-basic help clean

# Default target
help:
	@echo "AI Application Security Scanning Rules - Makefile"
	@echo ""
	@echo "Available targets:"
	@echo "  make test              - Run all tests for all languages"
	@echo "  make test-python       - Run all Python MCP server security tests"
	@echo "  make test-typescript   - Run all TypeScript MCP server security tests"
	@echo "  make test-go           - Run all Go MCP server security tests"
	@echo ""
	@echo "Python-specific targets:"
	@echo "  make test-python-critical  - Test ERROR level (critical) rule"
	@echo "  make test-python-dynamic   - Test WARNING level (dynamic URL) rule"
	@echo "  make test-python-basic     - Test INFO level (basic HTTP) rule"
	@echo ""
	@echo "  make clean             - Remove temporary files"

# Run all tests
test: test-python test-typescript test-go
	@echo "✅ All tests completed"

# Python tests
test-python: test-python-principle1 test-python-principle2
	@echo "✅ All Python tests completed"

test-python-principle1: test-python-critical test-python-dynamic test-python-basic
	@echo "✅ Python Principle 1 tests completed"

test-python-principle2: test-python-data-store-critical test-python-data-store-dynamic test-python-data-store-basic
	@echo "✅ Python Principle 2 tests completed"

test-python-critical:
	@echo "Testing Python ERROR level rule (unbounded external communication)..."
	@echo "Running on positive test cases (should detect vulnerabilities):"
	@semgrep --config rules/mcp-server-security/python/unbounded-external-communication-critical.yaml \
		tests/positives/mcp-server-security/python/unbounded-external-communication-critical.py \
		--metrics=off
	@echo ""
	@echo "Running on negative test cases (should have minimal/no findings):"
	@semgrep --config rules/mcp-server-security/python/unbounded-external-communication-critical.yaml \
		tests/negatives/mcp-server-security/python/unbounded-external-communication-critical.py \
		--metrics=off
	@echo ""

test-python-dynamic:
	@echo "Testing Python WARNING level rule (dynamic URL construction)..."
	@echo "Running on positive test cases (should detect dynamic URLs):"
	@semgrep --config rules/mcp-server-security/python/unbounded-external-communication-dynamic.yaml \
		tests/positives/mcp-server-security/python/unbounded-external-communication-dynamic.py \
		--metrics=off
	@echo ""
	@echo "Running on negative test cases (should have minimal/no findings):"
	@semgrep --config rules/mcp-server-security/python/unbounded-external-communication-dynamic.yaml \
		tests/negatives/mcp-server-security/python/unbounded-external-communication-dynamic.py \
		--metrics=off
	@echo ""

test-python-basic:
	@echo "Testing Python INFO level rule (basic HTTP communication)..."
	@echo "Running on positive test cases (should detect HTTP usage):"
	@semgrep --config rules/mcp-server-security/python/unbounded-external-communication-basic.yaml \
		tests/positives/mcp-server-security/python/unbounded-external-communication-basic.py \
		--metrics=off
	@echo ""
	@echo "Running on negative test cases (should have no findings):"
	@semgrep --config rules/mcp-server-security/python/unbounded-external-communication-basic.yaml \
		tests/negatives/mcp-server-security/python/unbounded-external-communication-basic.py \
		--metrics=off
	@echo ""

test-python-data-store-critical:
	@echo "Testing Python ERROR level rule (data store write/delete operations)..."
	@echo "Running on positive test cases (should detect write/delete operations):"
	@semgrep --config rules/mcp-server-security/python/data-store-access-critical.yaml \
		tests/positives/mcp-server-security/python/data-store-access-critical.py \
		--metrics=off
	@echo ""
	@echo "Running on negative test cases (should have minimal/no findings):"
	@semgrep --config rules/mcp-server-security/python/data-store-access-critical.yaml \
		tests/negatives/mcp-server-security/python/data-store-access-critical.py \
		--metrics=off
	@echo ""

test-python-data-store-dynamic:
	@echo "Testing Python WARNING level rule (dynamic data store queries)..."
	@echo "Running on positive test cases (should detect dynamic queries):"
	@semgrep --config rules/mcp-server-security/python/data-store-access-dynamic.yaml \
		tests/positives/mcp-server-security/python/data-store-access-dynamic.py \
		--metrics=off
	@echo ""
	@echo "Running on negative test cases (should have minimal/no findings):"
	@semgrep --config rules/mcp-server-security/python/data-store-access-dynamic.yaml \
		tests/negatives/mcp-server-security/python/data-store-access-dynamic.py \
		--metrics=off
	@echo ""

test-python-data-store-basic:
	@echo "Testing Python INFO level rule (all data store access)..."
	@echo "Running on positive test cases (should detect data store access):"
	@semgrep --config rules/mcp-server-security/python/data-store-access-basic.yaml \
		tests/positives/mcp-server-security/python/data-store-access-basic.py \
		--metrics=off
	@echo ""
	@echo "Running on negative test cases (should have no findings):"
	@semgrep --config rules/mcp-server-security/python/data-store-access-basic.yaml \
		tests/negatives/mcp-server-security/python/data-store-access-basic.py \
		--metrics=off
	@echo ""

# TypeScript tests
test-typescript: test-typescript-principle1 test-typescript-principle2
	@echo "✅ All TypeScript tests completed"

test-typescript-principle1: test-typescript-critical test-typescript-dynamic test-typescript-basic
	@echo "✅ TypeScript Principle 1 tests completed"

test-typescript-principle2: test-typescript-data-store-critical test-typescript-data-store-dynamic test-typescript-data-store-basic
	@echo "✅ TypeScript Principle 2 tests completed"

test-typescript-critical:
	@echo "Testing TypeScript ERROR level rule (unbounded external communication)..."
	@echo "Running on positive test cases (should detect vulnerabilities):"
	@semgrep --config rules/mcp-server-security/typescript/unbounded-external-communication-critical.yaml \
		tests/positives/mcp-server-security/typescript/unbounded-external-communication-critical.ts \
		--metrics=off
	@echo ""
	@echo "Running on negative test cases (should have minimal/no findings):"
	@semgrep --config rules/mcp-server-security/typescript/unbounded-external-communication-critical.yaml \
		tests/negatives/mcp-server-security/typescript/unbounded-external-communication-critical.ts \
		--metrics=off
	@echo ""

test-typescript-dynamic:
	@echo "Testing TypeScript WARNING level rule (dynamic URL construction)..."
	@echo "Running on positive test cases (should detect dynamic URLs):"
	@semgrep --config rules/mcp-server-security/typescript/unbounded-external-communication-dynamic.yaml \
		tests/positives/mcp-server-security/typescript/unbounded-external-communication-dynamic.ts \
		--metrics=off
	@echo ""
	@echo "Running on negative test cases (should have minimal/no findings):"
	@semgrep --config rules/mcp-server-security/typescript/unbounded-external-communication-dynamic.yaml \
		tests/negatives/mcp-server-security/typescript/unbounded-external-communication-dynamic.ts \
		--metrics=off
	@echo ""

test-typescript-basic:
	@echo "Testing TypeScript INFO level rule (basic HTTP communication)..."
	@echo "Running on positive test cases (should detect HTTP usage):"
	@semgrep --config rules/mcp-server-security/typescript/unbounded-external-communication-basic.yaml \
		tests/positives/mcp-server-security/typescript/unbounded-external-communication-basic.ts \
		--metrics=off
	@echo ""
	@echo "Running on negative test cases (should have no findings):"
	@semgrep --config rules/mcp-server-security/typescript/unbounded-external-communication-basic.yaml \
		tests/negatives/mcp-server-security/typescript/unbounded-external-communication-basic.ts \
		--metrics=off
	@echo ""

test-typescript-data-store-critical:
	@echo "Testing TypeScript ERROR level rule (data store write/delete operations)..."
	@echo "Running on positive test cases (should detect write/delete operations):"
	@semgrep --config rules/mcp-server-security/typescript/data-store-access-critical.yaml \
		tests/positives/mcp-server-security/typescript/data-store-access-critical.ts \
		--metrics=off
	@echo ""
	@echo "Running on negative test cases (should have minimal/no findings):"
	@semgrep --config rules/mcp-server-security/typescript/data-store-access-critical.yaml \
		tests/negatives/mcp-server-security/typescript/data-store-access-critical.ts \
		--metrics=off
	@echo ""

test-typescript-data-store-dynamic:
	@echo "Testing TypeScript WARNING level rule (dynamic data store queries)..."
	@echo "Running on positive test cases (should detect dynamic queries):"
	@semgrep --config rules/mcp-server-security/typescript/data-store-access-dynamic.yaml \
		tests/positives/mcp-server-security/typescript/data-store-access-dynamic.ts \
		--metrics=off
	@echo ""
	@echo "Running on negative test cases (should have minimal/no findings):"
	@semgrep --config rules/mcp-server-security/typescript/data-store-access-dynamic.yaml \
		tests/negatives/mcp-server-security/typescript/data-store-access-dynamic.ts \
		--metrics=off
	@echo ""

test-typescript-data-store-basic:
	@echo "Testing TypeScript INFO level rule (all data store access)..."
	@echo "Running on positive test cases (should detect data store access):"
	@semgrep --config rules/mcp-server-security/typescript/data-store-access-basic.yaml \
		tests/positives/mcp-server-security/typescript/data-store-access-basic.ts \
		--metrics=off
	@echo ""
	@echo "Running on negative test cases (should have no findings):"
	@semgrep --config rules/mcp-server-security/typescript/data-store-access-basic.yaml \
		tests/negatives/mcp-server-security/typescript/data-store-access-basic.ts \
		--metrics=off
	@echo ""

# Go tests
test-go: test-go-principle1 test-go-principle2
	@echo "✅ All Go tests completed"

test-go-principle1: test-go-critical test-go-dynamic test-go-basic
	@echo "✅ Go Principle 1 tests completed"

test-go-principle2: test-go-data-store-critical test-go-data-store-dynamic test-go-data-store-basic
	@echo "✅ Go Principle 2 tests completed"

test-go-critical:
	@echo "Testing Go ERROR level rule (unbounded external communication)..."
	@echo "Running on positive test cases (should detect vulnerabilities):"
	@semgrep --config rules/mcp-server-security/go/unbounded-external-communication-critical.yaml \
		tests/positives/mcp-server-security/go/unbounded-external-communication-critical.go \
		--metrics=off
	@echo ""
	@echo "Running on negative test cases (should have minimal/no findings):"
	@semgrep --config rules/mcp-server-security/go/unbounded-external-communication-critical.yaml \
		tests/negatives/mcp-server-security/go/unbounded-external-communication-critical.go \
		--metrics=off
	@echo ""

test-go-dynamic:
	@echo "Testing Go WARNING level rule (dynamic URL construction)..."
	@echo "Running on positive test cases (should detect dynamic URLs):"
	@semgrep --config rules/mcp-server-security/go/unbounded-external-communication-dynamic.yaml \
		tests/positives/mcp-server-security/go/unbounded-external-communication-dynamic.go \
		--metrics=off
	@echo ""
	@echo "Running on negative test cases (should have minimal/no findings):"
	@semgrep --config rules/mcp-server-security/go/unbounded-external-communication-dynamic.yaml \
		tests/negatives/mcp-server-security/go/unbounded-external-communication-dynamic.go \
		--metrics=off
	@echo ""

test-go-basic:
	@echo "Testing Go INFO level rule (basic HTTP communication)..."
	@echo "Running on positive test cases (should detect HTTP usage):"
	@semgrep --config rules/mcp-server-security/go/unbounded-external-communication-basic.yaml \
		tests/positives/mcp-server-security/go/unbounded-external-communication-basic.go \
		--metrics=off
	@echo ""
	@echo "Running on negative test cases (should have no findings):"
	@semgrep --config rules/mcp-server-security/go/unbounded-external-communication-basic.yaml \
		tests/negatives/mcp-server-security/go/unbounded-external-communication-basic.go \
		--metrics=off
	@echo ""

test-go-data-store-critical:
	@echo "Testing Go ERROR level rule (data store write/delete operations)..."
	@echo "Running on positive test cases (should detect write/delete operations):"
	@semgrep --config rules/mcp-server-security/go/data-store-access-critical.yaml \
		tests/positives/mcp-server-security/go/data-store-access-critical.go \
		--metrics=off
	@echo ""
	@echo "Running on negative test cases (should have minimal/no findings):"
	@semgrep --config rules/mcp-server-security/go/data-store-access-critical.yaml \
		tests/negatives/mcp-server-security/go/data-store-access-critical.go \
		--metrics=off
	@echo ""

test-go-data-store-dynamic:
	@echo "Testing Go WARNING level rule (dynamic data store queries)..."
	@echo "Running on positive test cases (should detect dynamic queries):"
	@semgrep --config rules/mcp-server-security/go/data-store-access-dynamic.yaml \
		tests/positives/mcp-server-security/go/data-store-access-dynamic.go \
		--metrics=off
	@echo ""
	@echo "Running on negative test cases (should have minimal/no findings):"
	@semgrep --config rules/mcp-server-security/go/data-store-access-dynamic.yaml \
		tests/negatives/mcp-server-security/go/data-store-access-dynamic.go \
		--metrics=off
	@echo ""

test-go-data-store-basic:
	@echo "Testing Go INFO level rule (all data store access)..."
	@echo "Running on positive test cases (should detect data store access):"
	@semgrep --config rules/mcp-server-security/go/data-store-access-basic.yaml \
		tests/positives/mcp-server-security/go/data-store-access-basic.go \
		--metrics=off
	@echo ""
	@echo "Running on negative test cases (should have no findings):"
	@semgrep --config rules/mcp-server-security/go/data-store-access-basic.yaml \
		tests/negatives/mcp-server-security/go/data-store-access-basic.go \
		--metrics=off
	@echo ""

# Clean temporary files
clean:
	@echo "Cleaning temporary files..."
	@find . -type f -name "*.pyc" -delete
	@find . -type d -name "__pycache__" -delete
	@find . -type d -name ".semgrep" -delete
	@echo "✅ Clean completed"
