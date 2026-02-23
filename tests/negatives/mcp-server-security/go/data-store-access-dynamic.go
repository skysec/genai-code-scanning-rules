package main

/*
Negative test cases for WARNING level data store access in MCP tools.
These cases SHOULD NOT be detected by the WARNING level rule.

Tests cover:
- Static/hardcoded queries (no dynamic components)
- Validated dynamic inputs (allowlists)
*/

import (
	"context"
	"database/sql"
	"fmt"

	"go.mongodb.org/mongo-driver/bson"
	"go.mongodb.org/mongo-driver/mongo"
	"go.mongodb.org/mongo-driver/mongo/options"
)

// ============================================================================
// Static SQL Queries - Should NOT be flagged
// ============================================================================

// ok: mcp-data-store-access-dynamic
func listUsers(db *sql.DB) ([]map[string]interface{}, error) {
	// MCP tool with hardcoded query - NO dynamic components
	rows, err := db.Query("SELECT id, username, email FROM users ORDER BY created_at DESC")
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	return nil, nil
}

// ok: mcp-data-store-access-dynamic
func getActiveUsers(db *sql.DB) ([]map[string]interface{}, error) {
	// MCP tool with hardcoded WHERE clause - NO dynamic components
	rows, err := db.Query("SELECT * FROM users WHERE status = 'active' ORDER BY username")
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	return nil, nil
}

// ok: mcp-data-store-access-dynamic
func getUserByID(db *sql.DB, userID int) (map[string]interface{}, error) {
	// MCP tool with parameterized query - NO dynamic SQL construction
	row := db.QueryRow("SELECT * FROM users WHERE id = ?", userID)
	return nil, row.Err()
}

// ok: mcp-data-store-access-dynamic
func searchUsersByEmail(db *sql.DB, email string) ([]map[string]interface{}, error) {
	// MCP tool with parameterized query - NO dynamic SQL construction
	rows, err := db.Query("SELECT * FROM users WHERE email LIKE ?", "%"+email+"%")
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	return nil, nil
}

// ============================================================================
// Validated Dynamic Inputs - Should NOT be flagged
// ============================================================================

var ALLOWED_SORT_FIELDS = []string{"username", "email", "created_at", "updated_at"}

// ok: mcp-data-store-access-dynamic
func listUsersSortedValidated(db *sql.DB, sortField string) ([]map[string]interface{}, error) {
	// MCP tool with validated sort field - Uses allowlist
	found := false
	for _, allowed := range ALLOWED_SORT_FIELDS {
		if sortField == allowed {
			found = true
			break
		}
	}
	if !found {
		return nil, fmt.Errorf("invalid sort field")
	}

	query := fmt.Sprintf("SELECT * FROM users ORDER BY %s", sortField)
	rows, err := db.Query(query)
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	return nil, nil
}

var ALLOWED_TABLES = []string{"users", "products", "orders"}

// ok: mcp-data-store-access-dynamic
func queryValidatedTable(db *sql.DB, tableName string, userID int) ([]map[string]interface{}, error) {
	// MCP tool with validated table name - Uses allowlist
	found := false
	for _, allowed := range ALLOWED_TABLES {
		if tableName == allowed {
			found = true
			break
		}
	}
	if !found {
		return nil, fmt.Errorf("unauthorized table access")
	}

	query := fmt.Sprintf("SELECT * FROM %s WHERE user_id = ?", tableName)
	rows, err := db.Query(query, userID)
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	return nil, nil
}

// ============================================================================
// MongoDB Static Queries - Should NOT be flagged
// ============================================================================

// ok: mcp-data-store-access-dynamic
func listMongoDBUsers(collection *mongo.Collection) ([]interface{}, error) {
	// MCP tool with static MongoDB query
	ctx := context.Background()
	opts := options.Find().SetSort(bson.D{{Key: "username", Value: 1}})
	cursor, err := collection.Find(ctx, bson.M{"status": "active"}, opts)
	if err != nil {
		return nil, err
	}
	defer cursor.Close(ctx)
	return nil, nil
}

// ok: mcp-data-store-access-dynamic
func findUserByIDMongoDB(collection *mongo.Collection, userID string) (interface{}, error) {
	// MCP tool with static MongoDB query
	ctx := context.Background()
	var result interface{}
	err := collection.FindOne(ctx, bson.M{"_id": userID}).Decode(&result)
	return result, err
}

// ok: mcp-data-store-access-dynamic
func countActiveUsersMongoDB(collection *mongo.Collection) (int64, error) {
	// MCP tool with static MongoDB count
	ctx := context.Background()
	count, err := collection.CountDocuments(ctx, bson.M{"status": "active"})
	return count, err
}

// ============================================================================
// MongoDB Validated Queries - Should NOT be flagged
// ============================================================================

var ALLOWED_SORT_MONGO = []string{"username", "email", "created_at"}

// ok: mcp-data-store-access-dynamic
func listMongoDBSortedValidated(collection *mongo.Collection, sortField string) ([]interface{}, error) {
	// MCP tool with validated MongoDB sort field
	found := false
	for _, allowed := range ALLOWED_SORT_MONGO {
		if sortField == allowed {
			found = true
			break
		}
	}
	if !found {
		return nil, fmt.Errorf("invalid sort field")
	}

	ctx := context.Background()
	opts := options.Find().SetSort(bson.D{{Key: sortField, Value: 1}})
	cursor, err := collection.Find(ctx, bson.M{}, opts)
	if err != nil {
		return nil, err
	}
	defer cursor.Close(ctx)
	return nil, nil
}

// ============================================================================
// Non-Database Operations - Should NOT be flagged
// ============================================================================

// ok: mcp-data-store-access-dynamic
func calculateTotal(items []map[string]interface{}) float64 {
	// MCP tool without database access
	total := 0.0
	for _, item := range items {
		if price, ok := item["price"].(float64); ok {
			total += price
		}
	}
	return total
}

// ok: mcp-data-store-access-dynamic
func formatUserData(userDict map[string]interface{}) map[string]interface{} {
	// MCP tool with dict manipulation only
	return map[string]interface{}{
		"name":   userDict["username"],
		"email":  userDict["email"],
		"joined": userDict["created_at"],
	}
}

// ok: mcp-data-store-access-dynamic
func validateInput(data, pattern string) bool {
	// MCP tool with validation logic only
	return len(data) > 0
}
