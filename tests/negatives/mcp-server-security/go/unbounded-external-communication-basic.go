// Negative test cases for basic HTTP communication detection (INFO level)
// These patterns SHOULD NOT be detected as they don't perform HTTP communication

package main

import (
	"fmt"
	"io"
	"net/http"
	"os"
	"strings"
)

// Test 1: Import statement only (no HTTP call)
// ok: just import, no actual HTTP usage

// Test 2: HTTP client creation without usage
func createClientOnly() *http.Client {
	// ok: creating client but not making requests
	return &http.Client{}
}

// Test 3: HTTP request creation without execution
func createRequestOnly() (*http.Request, error) {
	// ok: creating request but not executing it
	return http.NewRequest("GET", "https://api.example.com/data", nil)
}

// Test 4: Variable declaration
func declareVars() {
	// ok: just declarations
	var client *http.Client
	var req *http.Request
	var resp *http.Response
	_, _, _ = client, req, resp
}

// Test 5: String operations (not HTTP)
func stringOperations() string {
	// ok: just string operations
	url := "https://api.example.com/data"
	return strings.ToUpper(url)
}

// Test 6: File operations (not HTTP)
func fileOperations() error {
	// ok: file operations, not HTTP
	file, err := os.Open("data.txt")
	if err != nil {
		return err
	}
	defer file.Close()
	_, _ = io.ReadAll(file)
	return nil
}

// Test 7: HTTP status code checks (no actual request)
func checkStatusCodes(code int) bool {
	// ok: just status code logic
	return code >= 200 && code < 300
}

// Test 8: URL parsing (no HTTP call)
func parseURL(urlStr string) error {
	// ok: just parsing, not making requests
	_, err := http.ParseHTTP(urlStr)
	return err
}

// Test 9: HTTP method validation (no actual request)
func isValidMethod(method string) bool {
	// ok: just validation logic
	validMethods := []string{"GET", "POST", "PUT", "DELETE"}
	for _, m := range validMethods {
		if method == m {
			return true
		}
	}
	return false
}

// Test 10: Struct with HTTP client but no usage
type ClientWrapper struct {
	client *http.Client
}

func NewClientWrapper() *ClientWrapper {
	// ok: creating wrapper but not making requests
	return &ClientWrapper{
		client: &http.Client{},
	}
}

// Test 11: Helper function for URL building (no HTTP)
func buildURL(base string, path string) string {
	// ok: just string concatenation
	return base + "/" + path
}

// Test 12: HTTP header manipulation (no request)
func setHeaders(req *http.Request) {
	// ok: just setting headers on existing request
	req.Header.Set("Content-Type", "application/json")
	req.Header.Set("Authorization", "Bearer token")
}

// Test 13: Response type declarations
type APIResponse struct {
	Status int
	Data   string
}

func createResponse() APIResponse {
	// ok: just creating struct
	return APIResponse{
		Status: 200,
		Data:   "test",
	}
}

// Test 14: Error handling without HTTP
func handleError(err error) {
	// ok: just error handling
	if err != nil {
		fmt.Printf("Error: %v\n", err)
	}
}

// Test 15: Configuration struct
type HTTPConfig struct {
	BaseURL string
	Timeout int
	Retries int
}

func getConfig() HTTPConfig {
	// ok: just configuration
	return HTTPConfig{
		BaseURL: "https://api.example.com",
		Timeout: 30,
		Retries: 3,
	}
}

// Test 16: URL validation logic (no HTTP)
func isValidURL(urlStr string) bool {
	// ok: just validation
	return strings.HasPrefix(urlStr, "https://")
}

// Test 17: Mock response creation
func createMockResponse() *http.Response {
	// ok: creating mock, not making real request
	return &http.Response{
		StatusCode: 200,
		Body:       io.NopCloser(strings.NewReader("mock data")),
	}
}

// Test 18: Request body preparation (no HTTP call)
func prepareRequestBody(data string) io.Reader {
	// ok: just preparing data
	return strings.NewReader(data)
}

// Test 19: Response processing helper (assumes response exists)
func processResponse(resp *http.Response) (string, error) {
	// ok: processing existing response, not making request
	defer resp.Body.Close()
	body, err := io.ReadAll(resp.Body)
	return string(body), err
}

// Test 20: Interface definition
type HTTPClient interface {
	Get(url string) (*http.Response, error)
	Post(url string, contentType string, body io.Reader) (*http.Response, error)
}

// ok: just interface definition
