package main

/*
Negative test cases for ERROR level data store access in MCP tools.
These cases SHOULD NOT be detected by the ERROR level rule.

Tests cover:
- Read-only database operations (should be INFO, not ERROR)
- Non-database operations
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
// Read-Only SQL Operations - Should NOT be ERROR level
// ============================================================================

// ok: mcp-data-store-access-critical
func getUserByID(db *sql.DB, userID int) (map[string]interface{}, error) {
	// MCP tool with SELECT only - NOT write/delete
	row := db.QueryRow("SELECT * FROM users WHERE id = ?", userID)
	return nil, row.Err()
}

// ok: mcp-data-store-access-critical
func listAllUsers(db *sql.DB) ([]map[string]interface{}, error) {
	// MCP tool with SELECT only - NOT write/delete
	rows, err := db.Query("SELECT id, username, email FROM users")
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	return nil, nil
}

// ok: mcp-data-store-access-critical
func searchUsers(db *sql.DB, searchTerm string) ([]map[string]interface{}, error) {
	// MCP tool with SELECT only - NOT write/delete
	rows, err := db.Query("SELECT * FROM users WHERE username LIKE ?", "%"+searchTerm+"%")
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	return nil, nil
}

// ok: mcp-data-store-access-critical
func countUsers(db *sql.DB) (int, error) {
	// MCP tool with COUNT query - NOT write/delete
	var count int
	err := db.QueryRow("SELECT COUNT(*) FROM users").Scan(&count)
	return count, err
}

// ============================================================================
// MongoDB Read-Only Operations - Should NOT be ERROR level
// ============================================================================

// ok: mcp-data-store-access-critical
func findMongoDBUser(collection *mongo.Collection, userID string) (interface{}, error) {
	// MCP tool with MongoDB find_one - NOT write/delete
	ctx := context.Background()
	var result interface{}
	err := collection.FindOne(ctx, bson.M{"_id": userID}).Decode(&result)
	return result, err
}

// ok: mcp-data-store-access-critical
func listMongoDBUsers(collection *mongo.Collection, limit int64) ([]interface{}, error) {
	// MCP tool with MongoDB find - NOT write/delete
	ctx := context.Background()
	cursor, err := collection.Find(ctx, bson.M{})
	if err != nil {
		return nil, err
	}
	defer cursor.Close(ctx)
	return nil, nil
}

// ok: mcp-data-store-access-critical
func countMongoDBDocuments(collection *mongo.Collection, status string) (int64, error) {
	// MCP tool with MongoDB count - NOT write/delete
	ctx := context.Background()
	count, err := collection.CountDocuments(ctx, bson.M{"status": status})
	return count, err
}

// ============================================================================
// S3 Read-Only Operations - Should NOT be ERROR level
// ============================================================================

// ok: mcp-data-store-access-critical
func getS3Object(s3Client *s3.S3, bucket, key string) ([]byte, error) {
	// MCP tool with S3 get_object - NOT write/delete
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

// ok: mcp-data-store-access-critical
func listS3Objects(s3Client *s3.S3, bucket, prefix string) ([]*s3.Object, error) {
	// MCP tool with S3 list - NOT write/delete
	result, err := s3Client.ListObjectsV2(&s3.ListObjectsV2Input{
		Bucket: aws.String(bucket),
		Prefix: aws.String(prefix),
	})
	if err != nil {
		return nil, err
	}
	return result.Contents, nil
}

// ok: mcp-data-store-access-critical
func getS3Metadata(s3Client *s3.S3, bucket, key string) (map[string]*string, error) {
	// MCP tool with S3 head_object - NOT write/delete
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
// GORM Read-Only Operations - Should NOT be ERROR level
// ============================================================================

type User struct {
	ID    uint
	Email string
}

// ok: mcp-data-store-access-critical
func queryUsersGORM(db *gorm.DB) ([]User, error) {
	// MCP tool with GORM query - NOT write/delete
	var users []User
	err := db.Find(&users).Error
	return users, err
}

// ok: mcp-data-store-access-critical
func getUserGORM(db *gorm.DB, userID uint) (*User, error) {
	// MCP tool with GORM find - NOT write/delete
	var user User
	err := db.First(&user, userID).Error
	return &user, err
}

// ============================================================================
// Non-Database Operations - Should NOT be flagged
// ============================================================================

// ok: mcp-data-store-access-critical
func calculateSum(numbers []int) int {
	// MCP tool without database access
	sum := 0
	for _, n := range numbers {
		sum += n
	}
	return sum
}

// ok: mcp-data-store-access-critical
func formatText(text string, uppercase bool) string {
	// MCP tool with string manipulation only
	if uppercase {
		return text
	}
	return text
}

// ok: mcp-data-store-access-critical
func validateEmail(email string) bool {
	// MCP tool with validation logic only
	return len(email) > 0
}

// ok: mcp-data-store-access-critical
func processJSON(data map[string]interface{}) map[string]interface{} {
	// MCP tool with JSON processing only
	return data
}
