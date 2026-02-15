// Negative test cases for unbounded external communication (ERROR level)
// These patterns SHOULD NOT be detected as they implement proper validation

package main

import (
	"fmt"
	"io"
	"net/http"
	"net/url"
	"strings"
)

var ALLOWED_DOMAINS = []string{"api.example.com", "trusted-service.com"}

// Test 1: Hardcoded URL (safe)
func fetchHardcodedURL() (string, error) {
	// ok: hardcoded URL is safe
	resp, err := http.Get("https://api.example.com/data")
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 2: Domain allowlist validation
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

func fetchWithAllowlist(urlStr string) (string, error) {
	if !isAllowedDomain(urlStr) {
		return "", fmt.Errorf("domain not in allowlist")
	}
	// ok: validated against allowlist
	resp, err := http.Get(urlStr)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 3: URL validation function
func validateURL(urlStr string) error {
	parsed, err := url.Parse(urlStr)
	if err != nil {
		return err
	}
	if parsed.Scheme != "https" {
		return fmt.Errorf("only https allowed")
	}
	if !isAllowedDomain(urlStr) {
		return fmt.Errorf("domain not allowed")
	}
	return nil
}

func fetchWithValidation(urlStr string) (string, error) {
	if err := validateURL(urlStr); err != nil {
		return "", err
	}
	// ok: validated URL
	resp, err := http.Get(urlStr)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 4: Hardcoded base URL with validated path
func fetchWithValidatedPath(endpoint string) (string, error) {
	allowedPaths := []string{"users", "posts", "data"}
	isValid := false
	for _, path := range allowedPaths {
		if endpoint == path {
			isValid = true
			break
		}
	}
	if !isValid {
		return "", fmt.Errorf("invalid endpoint")
	}
	baseURL := "https://api.example.com"
	fullURL := fmt.Sprintf("%s/%s", baseURL, endpoint)
	// ok: hardcoded base with validated path
	resp, err := http.Get(fullURL)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 5: Scheme validation
func fetchWithSchemeValidation(urlStr string) (string, error) {
	parsed, err := url.Parse(urlStr)
	if err != nil {
		return "", err
	}
	if parsed.Scheme != "https" {
		return "", fmt.Errorf("only HTTPS allowed")
	}
	if !isAllowedDomain(urlStr) {
		return "", fmt.Errorf("domain not allowed")
	}
	// ok: scheme and domain validated
	resp, err := http.Get(urlStr)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 6: Localhost/internal check
func isInternalURL(urlStr string) bool {
	parsed, err := url.Parse(urlStr)
	if err != nil {
		return true
	}
	hostname := parsed.Hostname()
	return strings.Contains(hostname, "localhost") ||
		strings.Contains(hostname, "127.0.0.1") ||
		strings.Contains(hostname, "0.0.0.0")
}

func fetchWithInternalCheck(urlStr string) (string, error) {
	if isInternalURL(urlStr) {
		return "", fmt.Errorf("internal URLs not allowed")
	}
	if !isAllowedDomain(urlStr) {
		return "", fmt.Errorf("domain not allowed")
	}
	// ok: validated against internal and allowlist
	resp, err := http.Get(urlStr)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 7: Struct with validation
type ValidatedClient struct {
	baseURL string
}

func NewValidatedClient() *ValidatedClient {
	return &ValidatedClient{
		baseURL: "https://api.example.com",
	}
}

func (c *ValidatedClient) FetchData(endpoint string) (string, error) {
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
	fullURL := fmt.Sprintf("%s/%s", c.baseURL, endpoint)
	// ok: hardcoded base with validated endpoint
	resp, err := http.Get(fullURL)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 8: Multiple validation checks
func fetchWithMultipleValidations(urlStr string) (string, error) {
	parsed, err := url.Parse(urlStr)
	if err != nil {
		return "", err
	}

	// Scheme validation
	if parsed.Scheme != "https" {
		return "", fmt.Errorf("only HTTPS allowed")
	}

	// Domain allowlist
	if !isAllowedDomain(urlStr) {
		return "", fmt.Errorf("domain not allowed")
	}

	// Internal check
	if isInternalURL(urlStr) {
		return "", fmt.Errorf("internal URLs not allowed")
	}

	// ok: multiple validations applied
	resp, err := http.Get(urlStr)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 9: Hardcoded POST
func postHardcodedData() (string, error) {
	// ok: hardcoded URL
	resp, err := http.Post("https://api.example.com/submit", "application/json", nil)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 10: NewRequest with validation
func fetchWithNewRequestValidation(urlStr string) (string, error) {
	if !isAllowedDomain(urlStr) {
		return "", fmt.Errorf("domain not allowed")
	}
	// ok: validated domain
	req, err := http.NewRequest("GET", urlStr, nil)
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

// Test 11: Allowlist check with explicit error
func fetchWithExplicitCheck(urlStr string) (string, error) {
	parsed, err := url.Parse(urlStr)
	if err != nil {
		return "", err
	}

	allowed := false
	for _, domain := range ALLOWED_DOMAINS {
		if parsed.Hostname() == domain {
			allowed = true
			break
		}
	}

	if !allowed {
		return "", fmt.Errorf("domain not in allowlist")
	}

	// ok: explicit allowlist check
	resp, err := http.Get(urlStr)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 12: Struct with hardcoded URL
type APIClient struct {
	endpoint string
}

func NewAPIClient() *APIClient {
	return &APIClient{
		endpoint: "https://api.example.com/data",
	}
}

func (c *APIClient) FetchData() (string, error) {
	// ok: hardcoded URL in struct
	resp, err := http.Get(c.endpoint)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 13: Client with validated URL
func fetchWithClientValidation(urlStr string) (string, error) {
	if err := validateURL(urlStr); err != nil {
		return "", err
	}
	client := &http.Client{}
	// ok: validated URL
	resp, err := client.Get(urlStr)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 14: Config-based hardcoded URLs
type Config struct {
	APIURL string
}

func getConfig() Config {
	return Config{
		APIURL: "https://api.example.com",
	}
}

func fetchFromConfig() (string, error) {
	config := getConfig()
	// ok: config-based hardcoded URL
	resp, err := http.Get(config.APIURL)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 15: Path validation with base URL
func fetchWithPathValidation(path string) (string, error) {
	if strings.Contains(path, "..") {
		return "", fmt.Errorf("path traversal detected")
	}
	allowedPaths := []string{"api/users", "api/posts"}
	isValid := false
	for _, p := range allowedPaths {
		if path == p {
			isValid = true
			break
		}
	}
	if !isValid {
		return "", fmt.Errorf("invalid path")
	}
	baseURL := "https://api.example.com"
	fullURL := fmt.Sprintf("%s/%s", baseURL, path)
	// ok: validated path with hardcoded base
	resp, err := http.Get(fullURL)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}
