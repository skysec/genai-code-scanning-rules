// Positive test cases for dynamic URL construction (WARNING level)
// These patterns SHOULD be detected by the Semgrep rule as suspicious

package main

import (
	"fmt"
	"io"
	"net/http"
)

// Test 1: fmt.Sprintf with domain variable
func fetchWithDomain(domain string, path string) (string, error) {
	// ruleid: mcp-unbounded-external-communication-dynamic
	url := fmt.Sprintf("https://%s/%s", domain, path)
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 2: fmt.Sprintf with multiple variables
func fetchWithMultipleVars(protocol string, domain string, port string, endpoint string) (string, error) {
	// ruleid: mcp-unbounded-external-communication-dynamic
	url := fmt.Sprintf("%s://%s:%s/%s", protocol, domain, port, endpoint)
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 3: String concatenation
func fetchWithConcat(base string, endpoint string) (string, error) {
	// ruleid: mcp-unbounded-external-communication-dynamic
	url := base + "/" + endpoint
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 4: fmt.Sprintf with subdomain
func fetchSubdomain(subdomain string) (string, error) {
	// ruleid: mcp-unbounded-external-communication-dynamic
	url := fmt.Sprintf("https://%s.example.com/api", subdomain)
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 5: Dynamic port construction
func fetchWithPort(host string, port int) (string, error) {
	// ruleid: mcp-unbounded-external-communication-dynamic
	url := fmt.Sprintf("http://%s:%d/api", host, port)
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 6: Query parameter construction
func fetchWithQuery(baseURL string, query string) (string, error) {
	// ruleid: mcp-unbounded-external-communication-dynamic
	url := fmt.Sprintf("%s?q=%s", baseURL, query)
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 7: Path construction with variable
func fetchDynamicPath(resource string, id string) (string, error) {
	// ruleid: mcp-unbounded-external-communication-dynamic
	url := fmt.Sprintf("https://api.example.com/%s/%s", resource, id)
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 8: Multiple concatenations
func fetchWithChainedConcat(protocol string, host string, path string) (string, error) {
	// ruleid: mcp-unbounded-external-communication-dynamic
	url := protocol + "://" + host + "/" + path
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 9: Struct with dynamic URL construction
type DynamicFetcher struct {
	baseURL string
}

func NewDynamicFetcher(base string) *DynamicFetcher {
	return &DynamicFetcher{baseURL: base}
}

func (d *DynamicFetcher) Fetch(endpoint string) (string, error) {
	// ruleid: mcp-unbounded-external-communication-dynamic
	url := fmt.Sprintf("%s/%s", d.baseURL, endpoint)
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 10: API versioning in URL
func fetchWithVersion(version string, endpoint string) (string, error) {
	// ruleid: mcp-unbounded-external-communication-dynamic
	url := fmt.Sprintf("https://api.example.com/%s/%s", version, endpoint)
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 11: Environment-based URL
func fetchWithEnv(env string) (string, error) {
	// ruleid: mcp-unbounded-external-communication-dynamic
	url := fmt.Sprintf("https://%s-api.example.com/data", env)
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 12: NewRequest with dynamic URL
func fetchWithNewRequestDynamic(host string, path string) (string, error) {
	// ruleid: mcp-unbounded-external-communication-dynamic
	url := fmt.Sprintf("https://%s/%s", host, path)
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

// Test 13: HTTP client with dynamic URL
func fetchWithClientDynamic(server string, endpoint string) (string, error) {
	client := &http.Client{}
	// ruleid: mcp-unbounded-external-communication-dynamic
	url := fmt.Sprintf("https://%s/%s", server, endpoint)
	resp, err := client.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 14: POST with dynamic URL
func postWithDynamicURL(host string, data string) (string, error) {
	// ruleid: mcp-unbounded-external-communication-dynamic
	url := fmt.Sprintf("https://%s/submit", host)
	resp, err := http.Post(url, "application/json", nil)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 15: Multiple format parameters
func fetchWithMultipleParams(region string, service string, action string) (string, error) {
	// ruleid: mcp-unbounded-external-communication-dynamic
	url := fmt.Sprintf("https://%s.%s.amazonaws.com/%s", region, service, action)
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}
