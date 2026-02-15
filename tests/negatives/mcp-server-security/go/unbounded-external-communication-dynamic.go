// Negative test cases for dynamic URL construction (WARNING level)
// These patterns SHOULD NOT be detected as they use safe dynamic construction

package main

import (
	"fmt"
	"io"
	"net/http"
	"net/url"
)

// Test 1: Hardcoded base URL with validated path
func fetchWithValidatedPath(endpoint string) (string, error) {
	allowedEndpoints := []string{"users", "posts", "data"}
	isValid := false
	for _, e := range allowedEndpoints {
		if endpoint == e {
			isValid = true
			break
		}
	}
	if !isValid {
		return "", fmt.Errorf("invalid endpoint")
	}
	// ok: hardcoded base with validated path
	url := fmt.Sprintf("https://api.example.com/%s", endpoint)
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 2: URL construction with allowlist check
var ALLOWED_DOMAINS = []string{"api.example.com", "trusted-service.com"}

func isAllowedDomain(urlStr string) bool {
	parsed, err := url.Parse(urlStr)
	if err != nil {
		return false
	}
	for _, domain := range ALLOWED_DOMAINS {
		if parsed.Hostname() == domain {
			return true
		}
	}
	return false
}

func fetchWithDomainValidation(domain string, path string) (string, error) {
	constructedURL := fmt.Sprintf("https://%s/%s", domain, path)
	if !isAllowedDomain(constructedURL) {
		return "", fmt.Errorf("domain not in allowlist")
	}
	// ok: domain validated after construction
	resp, err := http.Get(constructedURL)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 3: Hardcoded base with numeric ID
func fetchByID(id int) (string, error) {
	// ok: hardcoded base with numeric parameter
	url := fmt.Sprintf("https://api.example.com/users/%d", id)
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 4: Hardcoded protocol and domain
func fetchWithStaticDomain(path string) (string, error) {
	// Validate path
	if len(path) > 100 {
		return "", fmt.Errorf("path too long")
	}
	// ok: protocol and domain are hardcoded
	url := "https://api.example.com/" + path
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 5: Query parameter with validation
func fetchWithValidatedQuery(query string) (string, error) {
	if len(query) > 50 {
		return "", fmt.Errorf("query too long")
	}
	// ok: hardcoded base, validated query parameter
	url := fmt.Sprintf("https://api.example.com/search?q=%s", url.QueryEscape(query))
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 6: Struct with hardcoded base and validated endpoint
type SafeClient struct {
	baseURL string
}

func NewSafeClient() *SafeClient {
	return &SafeClient{
		baseURL: "https://api.example.com",
	}
}

func (c *SafeClient) Fetch(endpoint string) (string, error) {
	allowedEndpoints := []string{"users", "posts"}
	isValid := false
	for _, e := range allowedEndpoints {
		if endpoint == e {
			isValid = true
			break
		}
	}
	if !isValid {
		return "", fmt.Errorf("invalid endpoint")
	}
	// ok: hardcoded base with validated endpoint
	url := fmt.Sprintf("%s/%s", c.baseURL, endpoint)
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 7: Path validation against traversal
func fetchWithPathTraversalCheck(path string) (string, error) {
	// Validate no path traversal
	if containsPathTraversal(path) {
		return "", fmt.Errorf("path traversal detected")
	}
	// ok: validated against path traversal
	url := fmt.Sprintf("https://api.example.com/%s", path)
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

func containsPathTraversal(path string) bool {
	return len(path) > 0 && (path[0] == '/' || path[0] == '\\')
}

// Test 8: Hardcoded subdomain with validated suffix
func fetchSubdomain(suffix string) (string, error) {
	allowedSuffixes := []string{"dev", "staging", "prod"}
	isValid := false
	for _, s := range allowedSuffixes {
		if suffix == s {
			isValid = true
			break
		}
	}
	if !isValid {
		return "", fmt.Errorf("invalid suffix")
	}
	// ok: validated suffix with hardcoded domain
	url := fmt.Sprintf("https://%s.api.example.com/data", suffix)
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 9: Resource ID with type validation
func fetchResource(resourceType string, id int) (string, error) {
	allowedTypes := []string{"users", "posts", "comments"}
	isValid := false
	for _, t := range allowedTypes {
		if resourceType == t {
			isValid = true
			break
		}
	}
	if !isValid {
		return "", fmt.Errorf("invalid resource type")
	}
	// ok: validated type with numeric ID
	url := fmt.Sprintf("https://api.example.com/%s/%d", resourceType, id)
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 10: Version-based URL with hardcoded versions
func fetchWithVersion(version string) (string, error) {
	allowedVersions := []string{"v1", "v2", "v3"}
	isValid := false
	for _, v := range allowedVersions {
		if version == v {
			isValid = true
			break
		}
	}
	if !isValid {
		return "", fmt.Errorf("invalid version")
	}
	// ok: validated version
	url := fmt.Sprintf("https://api.example.com/%s/data", version)
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 11: Multiple parameters with validation
func fetchWithMultipleValidations(category string, id int) (string, error) {
	allowedCategories := []string{"products", "services"}
	isValid := false
	for _, c := range allowedCategories {
		if category == c {
			isValid = true
			break
		}
	}
	if !isValid {
		return "", fmt.Errorf("invalid category")
	}
	if id < 1 || id > 1000 {
		return "", fmt.Errorf("invalid ID range")
	}
	// ok: both parameters validated
	url := fmt.Sprintf("https://api.example.com/%s/%d", category, id)
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 12: URL encoding with validation
func fetchWithEncoding(term string) (string, error) {
	if len(term) > 100 {
		return "", fmt.Errorf("term too long")
	}
	encoded := url.QueryEscape(term)
	// ok: properly encoded with validation
	url := fmt.Sprintf("https://api.example.com/search?term=%s", encoded)
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 13: NewRequest with validated URL
func fetchWithValidatedNewRequest(endpoint string) (string, error) {
	allowedEndpoints := []string{"users", "posts"}
	isValid := false
	for _, e := range allowedEndpoints {
		if endpoint == e {
			isValid = true
			break
		}
	}
	if !isValid {
		return "", fmt.Errorf("invalid endpoint")
	}
	url := fmt.Sprintf("https://api.example.com/%s", endpoint)
	// ok: validated endpoint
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

// Test 14: Hardcoded complete URL
func fetchHardcoded() (string, error) {
	// ok: completely hardcoded
	url := "https://api.example.com/data"
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 15: Config-based with validation
type Config struct {
	BaseURL         string
	AllowedPaths    []string
}

func getConfig() Config {
	return Config{
		BaseURL:      "https://api.example.com",
		AllowedPaths: []string{"users", "posts", "data"},
	}
}

func fetchWithConfig(path string) (string, error) {
	config := getConfig()
	isValid := false
	for _, p := range config.AllowedPaths {
		if path == p {
			isValid = true
			break
		}
	}
	if !isValid {
		return "", fmt.Errorf("path not in config")
	}
	// ok: config-based with path validation
	url := fmt.Sprintf("%s/%s", config.BaseURL, path)
	resp, err := http.Get(url)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}
