// Positive test cases for basic HTTP communication detection (INFO level)
// These patterns SHOULD be detected as they perform HTTP communication

package main

import (
	"bytes"
	"io"
	"net/http"
)

// Test 1: http.Get()
func testHTTPGet() (string, error) {
	// ruleid: mcp-unbounded-external-communication-basic
	resp, err := http.Get("https://api.example.com/data")
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 2: http.Post()
func testHTTPPost() (string, error) {
	// ruleid: mcp-unbounded-external-communication-basic
	resp, err := http.Post("https://api.example.com/submit", "application/json", nil)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 3: http.NewRequest()
func testNewRequest() (string, error) {
	// ruleid: mcp-unbounded-external-communication-basic
	req, err := http.NewRequest("GET", "https://api.example.com/data", nil)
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

// Test 4: http.Client.Get()
func testClientGet() (string, error) {
	client := &http.Client{}
	// ruleid: mcp-unbounded-external-communication-basic
	resp, err := client.Get("https://api.example.com/data")
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 5: http.Client.Post()
func testClientPost() (string, error) {
	client := &http.Client{}
	// ruleid: mcp-unbounded-external-communication-basic
	resp, err := client.Post("https://api.example.com/submit", "application/json", nil)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 6: http.Client.Do()
func testClientDo() (string, error) {
	req, _ := http.NewRequest("GET", "https://api.example.com/data", nil)
	client := &http.Client{}
	// ruleid: mcp-unbounded-external-communication-basic
	resp, err := client.Do(req)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 7: http.PostForm()
func testPostForm() (string, error) {
	// ruleid: mcp-unbounded-external-communication-basic
	resp, err := http.PostForm("https://api.example.com/form", nil)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 8: http.Head()
func testHead() error {
	// ruleid: mcp-unbounded-external-communication-basic
	resp, err := http.Head("https://api.example.com/check")
	if err != nil {
		return err
	}
	defer resp.Body.Close()
	return nil
}

// Test 9: Multiple HTTP calls in one function
func testMultipleCalls() error {
	// ruleid: mcp-unbounded-external-communication-basic
	resp1, err := http.Get("https://api.example.com/users")
	if err != nil {
		return err
	}
	defer resp1.Body.Close()

	// ruleid: mcp-unbounded-external-communication-basic
	resp2, err := http.Get("https://api.example.com/posts")
	if err != nil {
		return err
	}
	defer resp2.Body.Close()

	return nil
}

// Test 10: Struct method with HTTP call
type APIClient struct {
	baseURL string
}

func (c *APIClient) FetchData() (string, error) {
	// ruleid: mcp-unbounded-external-communication-basic
	resp, err := http.Get(c.baseURL)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 11: HTTP with custom headers
func testWithHeaders() (string, error) {
	req, _ := http.NewRequest("GET", "https://api.example.com/data", nil)
	req.Header.Set("Authorization", "Bearer token")
	client := &http.Client{}
	// ruleid: mcp-unbounded-external-communication-basic
	resp, err := client.Do(req)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 12: HTTP PUT request
func testPutRequest() (string, error) {
	req, _ := http.NewRequest("PUT", "https://api.example.com/update", nil)
	client := &http.Client{}
	// ruleid: mcp-unbounded-external-communication-basic
	resp, err := client.Do(req)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 13: HTTP DELETE request
func testDeleteRequest() error {
	req, _ := http.NewRequest("DELETE", "https://api.example.com/delete/123", nil)
	client := &http.Client{}
	// ruleid: mcp-unbounded-external-communication-basic
	resp, err := client.Do(req)
	if err != nil {
		return err
	}
	defer resp.Body.Close()
	return nil
}

// Test 14: HTTP with request body
func testWithBody(jsonData []byte) (string, error) {
	req, _ := http.NewRequest("POST", "https://api.example.com/data", bytes.NewBuffer(jsonData))
	req.Header.Set("Content-Type", "application/json")
	client := &http.Client{}
	// ruleid: mcp-unbounded-external-communication-basic
	resp, err := client.Do(req)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 15: HTTP in error handling path
func testWithErrorHandling() (string, error) {
	// ruleid: mcp-unbounded-external-communication-basic
	resp, err := http.Get("https://api.example.com/data")
	if err != nil {
		// Retry logic
		// ruleid: mcp-unbounded-external-communication-basic
		resp, err = http.Get("https://backup.example.com/data")
		if err != nil {
			return "", err
		}
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 16: HTTP in loop
func testInLoop(urls []string) error {
	for _, url := range urls {
		// ruleid: mcp-unbounded-external-communication-basic
		resp, err := http.Get(url)
		if err != nil {
			continue
		}
		resp.Body.Close()
	}
	return nil
}

// Test 17: HTTP with timeout configuration
func testWithTimeout() (string, error) {
	client := &http.Client{}
	// ruleid: mcp-unbounded-external-communication-basic
	resp, err := client.Get("https://api.example.com/data")
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 18: HTTP PATCH request
func testPatchRequest() (string, error) {
	req, _ := http.NewRequest("PATCH", "https://api.example.com/partial-update", nil)
	client := &http.Client{}
	// ruleid: mcp-unbounded-external-communication-basic
	resp, err := client.Do(req)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 19: HTTP with query parameters
func testWithQueryParams() (string, error) {
	// ruleid: mcp-unbounded-external-communication-basic
	resp, err := http.Get("https://api.example.com/search?q=test&limit=10")
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}

// Test 20: HTTP OPTIONS request
func testOptionsRequest() (string, error) {
	req, _ := http.NewRequest("OPTIONS", "https://api.example.com/resource", nil)
	client := &http.Client{}
	// ruleid: mcp-unbounded-external-communication-basic
	resp, err := client.Do(req)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	return string(body), nil
}
