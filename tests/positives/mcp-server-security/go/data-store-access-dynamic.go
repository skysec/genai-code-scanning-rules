package main

/*
Positive test cases for WARNING level data store access in MCP tools.
These cases SHOULD be detected by the rule.

Tests cover:
- Dynamic SQL queries with user/LLM input (ORDER BY, WHERE clauses)
- Dynamic collection/table access for read operations
- fmt.Sprintf with dynamic field names
- Unbounded read access patterns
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
// Dynamic SQL ORDER BY - WARNING
// ============================================================================

// ruleid: mcp-data-store-access-dynamic
func listUsersSorted(db *sql.DB, sortField string) ([]map[string]interface{}, error) {
	// MCP tool with dynamic ORDER BY - WARNING
	query := fmt.Sprintf("SELECT * FROM users ORDER BY %s", sortField)
	rows, err := db.Query(query)
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	return nil, nil
}

// ruleid: mcp-data-store-access-dynamic
func getProductsSorted(db *sql.DB, sortBy, direction string) ([]map[string]interface{}, error) {
	// MCP tool with dynamic ORDER BY and direction - WARNING
	query := fmt.Sprintf("SELECT * FROM products ORDER BY %s %s", sortBy, direction)
	rows, err := db.Query(query)
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	return nil, nil
}

// ============================================================================
// Dynamic SQL WHERE Clauses - WARNING
// ============================================================================

// ruleid: mcp-data-store-access-dynamic
func searchUsersDynamic(db *sql.DB, filterField, filterValue string) ([]map[string]interface{}, error) {
	// MCP tool with dynamic WHERE clause - WARNING
	query := fmt.Sprintf("SELECT * FROM users WHERE %s = '%s'", filterField, filterValue)
	rows, err := db.Query(query)
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	return nil, nil
}

// ruleid: mcp-data-store-access-dynamic
func queryWithCondition(db *sql.DB, tableName, condition string) ([]map[string]interface{}, error) {
	// MCP tool with dynamic WHERE clause - WARNING
	query := fmt.Sprintf("SELECT * FROM %s WHERE %s", tableName, condition)
	rows, err := db.Query(query)
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	return nil, nil
}

// ============================================================================
// Dynamic SQL Column Selection - WARNING
// ============================================================================

// ruleid: mcp-data-store-access-dynamic
func getUserFields(db *sql.DB, userID int, fields string) (map[string]interface{}, error) {
	// MCP tool with dynamic column selection - WARNING
	query := fmt.Sprintf("SELECT %s FROM users WHERE id = ?", fields)
	row := db.QueryRow(query, userID)
	return nil, row.Err()
}

// ruleid: mcp-data-store-access-dynamic
func selectDynamicColumns(db *sql.DB, columns, tableName string) ([]map[string]interface{}, error) {
	// MCP tool with dynamic columns and table - WARNING
	query := fmt.Sprintf("SELECT %s FROM %s", columns, tableName)
	rows, err := db.Query(query)
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	return nil, nil
}

// ============================================================================
// Dynamic SQL JOINs - WARNING
// ============================================================================

// ruleid: mcp-data-store-access-dynamic
func joinTables(db *sql.DB, joinTable, joinCondition string) ([]map[string]interface{}, error) {
	// MCP tool with dynamic JOIN - WARNING
	query := fmt.Sprintf("SELECT * FROM users JOIN %s ON %s", joinTable, joinCondition)
	rows, err := db.Query(query)
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	return nil, nil
}

// ============================================================================
// Dynamic SQL LIMIT/OFFSET - WARNING
// ============================================================================

// ruleid: mcp-data-store-access-dynamic
func paginateResults(db *sql.DB, pageSize, offset int) ([]map[string]interface{}, error) {
	// MCP tool with dynamic LIMIT/OFFSET - WARNING
	query := fmt.Sprintf("SELECT * FROM users LIMIT %d OFFSET %d", pageSize, offset)
	rows, err := db.Query(query)
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	return nil, nil
}

// ============================================================================
// MongoDB Dynamic Sorting - WARNING
// ============================================================================

// ruleid: mcp-data-store-access-dynamic
func listMongoDBSorted(collection *mongo.Collection, sortField string, direction int) ([]interface{}, error) {
	// MCP tool with dynamic MongoDB sort - WARNING
	ctx := context.Background()
	opts := options.Find().SetSort(bson.D{{Key: sortField, Value: direction}})
	cursor, err := collection.Find(ctx, bson.M{}, opts)
	if err != nil {
		return nil, err
	}
	defer cursor.Close(ctx)
	return nil, nil
}

// ============================================================================
// MongoDB Dynamic Queries - WARNING
// ============================================================================

// ruleid: mcp-data-store-access-dynamic
func findByField(collection *mongo.Collection, fieldName, fieldValue string) ([]interface{}, error) {
	// MCP tool with dynamic MongoDB query field - WARNING
	ctx := context.Background()
	filter := bson.M{fieldName: fieldValue}
	cursor, err := collection.Find(ctx, filter)
	if err != nil {
		return nil, err
	}
	defer cursor.Close(ctx)
	return nil, nil
}

// ============================================================================
// MongoDB Dynamic Aggregation - WARNING
// ============================================================================

// ruleid: mcp-data-store-access-dynamic
func aggregateByField(collection *mongo.Collection, groupField string) ([]interface{}, error) {
	// MCP tool with dynamic aggregation field - WARNING
	ctx := context.Background()
	pipeline := mongo.Pipeline{
		{{Key: "$group", Value: bson.D{
			{Key: "_id", Value: "$" + groupField},
			{Key: "total", Value: bson.D{{Key: "$sum", Value: "$amount"}}},
		}}},
	}
	cursor, err := collection.Aggregate(ctx, pipeline)
	if err != nil {
		return nil, err
	}
	defer cursor.Close(ctx)
	return nil, nil
}

// ============================================================================
// Mixed Dynamic Patterns - WARNING
// ============================================================================

// ruleid: mcp-data-store-access-dynamic
func advancedSearch(db *sql.DB, tableName, searchField, sortBy string, limit int) ([]map[string]interface{}, error) {
	// MCP tool with multiple dynamic components - WARNING
	query := fmt.Sprintf("SELECT * FROM %s WHERE %s IS NOT NULL ORDER BY %s LIMIT %d",
		tableName, searchField, sortBy, limit)
	rows, err := db.Query(query)
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	return nil, nil
}
