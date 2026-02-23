package main

/*
Negative test cases for INFO level data store access in MCP tools.
These cases SHOULD NOT be detected by the rule.

Tests cover:
- Functions without database/object store access
*/

// ============================================================================
// Non-Database Operations - Should NOT be flagged
// ============================================================================

// ok: mcp-data-store-access-basic
func calculateSum(numbers []int) int {
	// MCP tool without database access
	sum := 0
	for _, n := range numbers {
		sum += n
	}
	return sum
}

// ok: mcp-data-store-access-basic
func formatText(text string, uppercase bool) string {
	// MCP tool with string manipulation only
	if uppercase {
		return text
	}
	return text
}

// ok: mcp-data-store-access-basic
func validateEmail(email string) bool {
	// MCP tool with validation logic only
	return len(email) > 0
}

// ok: mcp-data-store-access-basic
func processJSON(data map[string]interface{}) map[string]interface{} {
	// MCP tool with JSON processing only
	return data
}

// ok: mcp-data-store-access-basic
func sortList(items []int, reverse bool) []int {
	// MCP tool with list sorting - NO database access
	// Simple bubble sort for demonstration
	n := len(items)
	for i := 0; i < n; i++ {
		for j := 0; j < n-i-1; j++ {
			if reverse {
				if items[j] < items[j+1] {
					items[j], items[j+1] = items[j+1], items[j]
				}
			} else {
				if items[j] > items[j+1] {
					items[j], items[j+1] = items[j+1], items[j]
				}
			}
		}
	}
	return items
}

// ok: mcp-data-store-access-basic
func filterList(items []int, predicate string) []int {
	// MCP tool with list filtering - NO database access
	var result []int
	for _, item := range items {
		if predicate == "even" && item%2 == 0 {
			result = append(result, item)
		} else if predicate == "odd" && item%2 != 0 {
			result = append(result, item)
		}
	}
	return result
}

// ok: mcp-data-store-access-basic
func generateReport(data map[string]interface{}) string {
	// MCP tool with report generation - NO database access
	report := "=== Report ===\n"
	for key, value := range data {
		report += key + ": " + value.(string) + "\n"
	}
	return report
}

// ok: mcp-data-store-access-basic
func calculateStatistics(numbers []float64) map[string]float64 {
	// MCP tool with calculations - NO database access
	if len(numbers) == 0 {
		return map[string]float64{}
	}

	sum := 0.0
	for _, n := range numbers {
		sum += n
	}
	mean := sum / float64(len(numbers))

	return map[string]float64{
		"mean": mean,
		"sum":  sum,
	}
}

// ok: mcp-data-store-access-basic
func readLocalFile(filePath string) (string, error) {
	// MCP tool with file I/O - NO database access
	// Note: This is file system access, not database access
	return "", nil
}

// ok: mcp-data-store-access-basic
func writeLocalFile(filePath, content string) error {
	// MCP tool with file write - NO database access
	// Note: This is file system access, not database access
	return nil
}

// ok: mcp-data-store-access-basic
func convertUnits(value float64, fromUnit, toUnit string) float64 {
	// MCP tool with unit conversion - NO database access
	conversions := map[string]map[string]float64{
		"celsius": {
			"fahrenheit": 9.0 / 5.0,
		},
		"fahrenheit": {
			"celsius": 5.0 / 9.0,
		},
	}

	if conversion, ok := conversions[fromUnit][toUnit]; ok {
		return value * conversion
	}
	return value
}

// ok: mcp-data-store-access-basic
func encryptText(text, key string) string {
	// MCP tool with encryption - NO database access
	// Simplified example
	return text + key
}
