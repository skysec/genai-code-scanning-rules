package main

/*
Positive test cases for INFO level data store access in MCP tools.
These cases SHOULD be detected by the rule.

Tests cover:
- Any SQL database access (read-only included)
- Any NoSQL database access
- Any object store access
- ORM queries
*/

import (
	"context"
	"database/sql"

	"github.com/aws/aws-sdk-go/aws"
	"github.com/aws/aws-sdk-go/service/s3"
	"go.mongodb.org/mongo-driver/bson"
	"go.mongodb.org/mongo-driver/mongo"
	"gorm.io/gorm"
)

// ============================================================================
// SQL READ Operations - INFO
// ============================================================================

// ruleid: mcp-data-store-access-basic
func getUserByID(db *sql.DB, userID int) (map[string]interface{}, error) {
	// MCP tool with SQL SELECT - INFO
	row := db.QueryRow("SELECT * FROM users WHERE id = ?", userID)
	return nil, row.Err()
}

// ruleid: mcp-data-store-access-basic
func listAllUsers(db *sql.DB) ([]map[string]interface{}, error) {
	// MCP tool with SQL SELECT - INFO
	rows, err := db.Query("SELECT id, username, email FROM users")
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	return nil, nil
}

// ruleid: mcp-data-store-access-basic
func searchUsers(db *sql.DB, searchTerm string) ([]map[string]interface{}, error) {
	// MCP tool with SQL LIKE query - INFO
	rows, err := db.Query("SELECT * FROM users WHERE username LIKE ?", "%"+searchTerm+"%")
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	return nil, nil
}

// ruleid: mcp-data-store-access-basic
func countActiveUsers(db *sql.DB) (int, error) {
	// MCP tool with COUNT query - INFO
	var count int
	err := db.QueryRow("SELECT COUNT(*) FROM users WHERE status = 'active'").Scan(&count)
	return count, err
}

// ============================================================================
// MongoDB READ Operations - INFO
// ============================================================================

// ruleid: mcp-data-store-access-basic
func findMongoDBUser(collection *mongo.Collection, userID string) (interface{}, error) {
	// MCP tool with MongoDB find_one - INFO
	ctx := context.Background()
	var result interface{}
	err := collection.FindOne(ctx, bson.M{"_id": userID}).Decode(&result)
	return result, err
}

// ruleid: mcp-data-store-access-basic
func listMongoDBUsers(collection *mongo.Collection, limit int64) ([]interface{}, error) {
	// MCP tool with MongoDB find - INFO
	ctx := context.Background()
	cursor, err := collection.Find(ctx, bson.M{})
	if err != nil {
		return nil, err
	}
	defer cursor.Close(ctx)
	return nil, nil
}

// ruleid: mcp-data-store-access-basic
func countMongoDBDocuments(collection *mongo.Collection, status string) (int64, error) {
	// MCP tool with MongoDB count - INFO
	ctx := context.Background()
	count, err := collection.CountDocuments(ctx, bson.M{"status": status})
	return count, err
}

// ruleid: mcp-data-store-access-basic
func aggregateMongoDBSales(collection *mongo.Collection) ([]interface{}, error) {
	// MCP tool with MongoDB aggregation - INFO
	ctx := context.Background()
	pipeline := mongo.Pipeline{
		{{Key: "$group", Value: bson.D{
			{Key: "_id", Value: "$product"},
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
// S3 READ Operations - INFO
// ============================================================================

// ruleid: mcp-data-store-access-basic
func getS3Object(s3Client *s3.S3, bucket, key string) ([]byte, error) {
	// MCP tool with S3 get_object - INFO
	result, err := s3Client.GetObject(&s3.GetObjectInput{
		Bucket: aws.String(bucket),
		Key:    aws.String(key),
	})
	if err != nil {
		return nil, err
	}
	defer result.Body.Close()
	return nil, nil
}

// ruleid: mcp-data-store-access-basic
func listS3Objects(s3Client *s3.S3, bucket, prefix string) ([]*s3.Object, error) {
	// MCP tool with S3 list - INFO
	result, err := s3Client.ListObjectsV2(&s3.ListObjectsV2Input{
		Bucket: aws.String(bucket),
		Prefix: aws.String(prefix),
	})
	if err != nil {
		return nil, err
	}
	return result.Contents, nil
}

// ruleid: mcp-data-store-access-basic
func getS3Metadata(s3Client *s3.S3, bucket, key string) (map[string]*string, error) {
	// MCP tool with S3 head_object - INFO
	result, err := s3Client.HeadObject(&s3.HeadObjectInput{
		Bucket: aws.String(bucket),
		Key:    aws.String(key),
	})
	if err != nil {
		return nil, err
	}
	return result.Metadata, nil
}

// ============================================================================
// GORM Operations - INFO
// ============================================================================

type User struct {
	ID    uint
	Email string
}

// ruleid: mcp-data-store-access-basic
func queryUsersGORM(db *gorm.DB) ([]User, error) {
	// MCP tool with GORM query - INFO
	var users []User
	err := db.Find(&users).Error
	return users, err
}

// ruleid: mcp-data-store-access-basic
func getUserGORM(db *gorm.DB, userID uint) (*User, error) {
	// MCP tool with GORM find - INFO
	var user User
	err := db.First(&user, userID).Error
	return &user, err
}

// ============================================================================
// Write Operations (also caught by ERROR level) - INFO
// ============================================================================

// ruleid: mcp-data-store-access-basic
func deleteUser(db *sql.DB, userID string) error {
	// MCP tool with DELETE - INFO (also ERROR level)
	_, err := db.Exec("DELETE FROM users WHERE id = ?", userID)
	return err
}

// ruleid: mcp-data-store-access-basic
func updateUserRole(db *sql.DB, userID, newRole string) error {
	// MCP tool with UPDATE - INFO (also ERROR level)
	_, err := db.Exec("UPDATE users SET role = ? WHERE id = ?", newRole, userID)
	return err
}

// ruleid: mcp-data-store-access-basic
func createUser(db *sql.DB, username, email string) error {
	// MCP tool with INSERT - INFO (also ERROR level)
	_, err := db.Exec("INSERT INTO users (username, email) VALUES (?, ?)", username, email)
	return err
}

// ============================================================================
// Mixed Database Operations - INFO
// ============================================================================

// ruleid: mcp-data-store-access-basic
func getUserDashboard(db *sql.DB, userID int) (map[string]interface{}, error) {
	// MCP tool with multiple queries - INFO
	var user map[string]interface{}
	db.QueryRow("SELECT * FROM users WHERE id = ?", userID)

	rows, _ := db.Query("SELECT * FROM orders WHERE user_id = ?", userID)
	defer rows.Close()

	var total int
	db.QueryRow("SELECT SUM(amount) FROM transactions WHERE user_id = ?", userID).Scan(&total)

	return user, nil
}
