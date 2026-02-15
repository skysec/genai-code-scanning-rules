// Positive test cases for unbounded external communication (ERROR level)
// These patterns SHOULD be detected by the Semgrep rule as critical vulnerabilities

package main

import (
	"fmt"
	"io"
	"net/http"
)

// Test 1: Direct parameter to http.Get()
func fetchURLDirect(url string) (string, error) {
	// ruleid: mcp-unbounded-external-communication-critical
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 2: Direct parameter to http.Post()
func postDataDirect(url string, data string) (string, error) {
	// ruleid: mcp-unbounded-external-communication-critical
	resp, err := http.Post(url, "application/json", nil)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 3: Variable indirection
func fetchWithVariable(endpoint string) (string, error) {
	targetURL := endpoint
	// ruleid: mcp-unbounded-external-communication-critical
	resp, err := http.Get(targetURL)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 4: String formatting
func fetchWithFormat(domain string, path string) (string, error) {
	url := fmt.Sprintf("https://%s/%s", domain, path)
	// ruleid: mcp-unbounded-external-communication-critical
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 5: String concatenation
func fetchWithConcat(base string, endpoint string) (string, error) {
	url := base + "/" + endpoint
	// ruleid: mcp-unbounded-external-communication-critical
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 6: http.NewRequest with parameter
func fetchWithNewRequest(url string) (string, error) {
	// ruleid: mcp-unbounded-external-communication-critical
	req, err := http.NewRequest("GET", url, nil)
	if err != nil {
		return "", err
	}
	client := &http.Client{}
	resp, err := client.Do(req)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 7: Method with multiple HTTP operations
func sendRequest(url string, method string, data string) (string, error) {
	var resp *http.Response
	var err error

	switch method {
	case "GET":
		// ruleid: mcp-unbounded-external-communication-critical
		resp, err = http.Get(url)
	case "POST":
		// ruleid: mcp-unbounded-external-communication-critical
		resp, err = http.Post(url, "application/json", nil)
	}

	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 8: Struct method with URL parameter
type DataFetcher struct{}

func (d *DataFetcher) Fetch(url string) (string, error) {
	// ruleid: mcp-unbounded-external-communication-critical
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 9: Struct with instance variable
type APIClient struct {
	endpoint string
}

func NewAPIClient(endpoint string) *APIClient {
	return &APIClient{endpoint: endpoint}
}

func (c *APIClient) FetchData() (string, error) {
	// ruleid: mcp-unbounded-external-communication-critical
	resp, err := http.Get(c.endpoint)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 10: Using http.Client.Get()
func fetchWithClient(url string) (string, error) {
	client := &http.Client{}
	// ruleid: mcp-unbounded-external-communication-critical
	resp, err := client.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}
