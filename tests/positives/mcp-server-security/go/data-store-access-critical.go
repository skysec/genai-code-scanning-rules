package main

/*
Positive test cases for ERROR level data store access in MCP tools.
These cases SHOULD be detected by the rule.

Tests cover:
- SQL DELETE operations
- SQL UPDATE operations
- SQL INSERT operations
- NoSQL delete operations
- NoSQL update operations
- Object store delete operations
- Object store write operations
- Unbounded table/collection access
- ORM delete/update operations
*/

import (
	"context"
	"database/sql"
	"fmt"

	"github.com/aws/aws-sdk-go/aws"
	"github.com/aws/aws-sdk-go/service/s3"
	"go.mongodb.org/mongo-driver/bson"
	"go.mongodb.org/mongo-driver/mongo"
	"gorm.io/gorm"
)

// ============================================================================
// SQL DELETE Operations - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
func deleteUser(db *sql.DB, userID string) error {
	// MCP tool with DELETE operation - CRITICAL
	_, err := db.Exec("DELETE FROM users WHERE id = ?", userID)
	return err
}

// ruleid: mcp-data-store-access-critical
func deleteOrder(db *sql.DB, orderID int) error {
	// MCP tool with DELETE operation - CRITICAL
	query := fmt.Sprintf("DELETE FROM orders WHERE id = %d", orderID)
	_, err := db.Exec(query)
	return err
}

// ============================================================================
// SQL UPDATE Operations - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
func updateUserRole(db *sql.DB, userID string, newRole string) error {
	// MCP tool with UPDATE operation - CRITICAL
	_, err := db.Exec("UPDATE users SET role = ? WHERE id = ?", newRole, userID)
	return err
}

// ruleid: mcp-data-store-access-critical
func updateProductPrice(db *sql.DB, productID int, newPrice float64) error {
	// MCP tool with UPDATE operation - CRITICAL
	query := fmt.Sprintf("UPDATE products SET price = %f WHERE id = %d", newPrice, productID)
	_, err := db.Exec(query)
	return err
}

// ============================================================================
// SQL INSERT Operations - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
func createAdminUser(db *sql.DB, username, password string) error {
	// MCP tool with INSERT operation - CRITICAL
	_, err := db.Exec("INSERT INTO users (username, password, role) VALUES (?, ?, 'admin')",
		username, password)
	return err
}

// ruleid: mcp-data-store-access-critical
func addTransaction(db *sql.DB, userID int, amount float64) error {
	// MCP tool with INSERT operation - CRITICAL
	query := fmt.Sprintf("INSERT INTO transactions (user_id, amount) VALUES (%d, %f)", userID, amount)
	_, err := db.Exec(query)
	return err
}

// ============================================================================
// Unbounded Table Access - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
func queryAnyTable(db *sql.DB, tableName, whereClause string) ([]map[string]interface{}, error) {
	// MCP tool with unbounded table access - CRITICAL
	query := fmt.Sprintf("SELECT * FROM %s WHERE %s", tableName, whereClause)
	rows, err := db.Query(query)
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	return nil, nil
}

// ruleid: mcp-data-store-access-critical
func deleteFromTable(db *sql.DB, tableName string, recordID int) error {
	// MCP tool with unbounded DELETE access - CRITICAL
	query := fmt.Sprintf("DELETE FROM %s WHERE id = ?", tableName)
	_, err := db.Exec(query, recordID)
	return err
}

// ruleid: mcp-data-store-access-critical
func updateAnyTable(db *sql.DB, tableName, field, value string, recordID int) error {
	// MCP tool with unbounded UPDATE access - CRITICAL
	query := fmt.Sprintf("UPDATE %s SET %s = ? WHERE id = ?", tableName, field)
	_, err := db.Exec(query, value, recordID)
	return err
}

// ============================================================================
// MongoDB DELETE Operations - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
func deleteMongoDBUser(collection *mongo.Collection, userID string) error {
	// MCP tool with MongoDB delete - CRITICAL
	ctx := context.Background()
	_, err := collection.DeleteOne(ctx, bson.M{"_id": userID})
	return err
}

// ruleid: mcp-data-store-access-critical
func deleteManyDocuments(collection *mongo.Collection, status string) error {
	// MCP tool with MongoDB delete_many - CRITICAL
	ctx := context.Background()
	_, err := collection.DeleteMany(ctx, bson.M{"status": status})
	return err
}

// ============================================================================
// MongoDB UPDATE Operations - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
func updateMongoDBUser(collection *mongo.Collection, userID, newRole string) error {
	// MCP tool with MongoDB update - CRITICAL
	ctx := context.Background()
	_, err := collection.UpdateOne(ctx, bson.M{"_id": userID}, bson.M{"$set": bson.M{"role": newRole}})
	return err
}

// ruleid: mcp-data-store-access-critical
func updateManyPrices(collection *mongo.Collection, category string, newPrice float64) error {
	// MCP tool with MongoDB update_many - CRITICAL
	ctx := context.Background()
	_, err := collection.UpdateMany(ctx, bson.M{"category": category}, bson.M{"$set": bson.M{"price": newPrice}})
	return err
}

// ruleid: mcp-data-store-access-critical
func replaceDocument(collection *mongo.Collection, docID string, newData interface{}) error {
	// MCP tool with MongoDB replace_one - CRITICAL
	ctx := context.Background()
	_, err := collection.ReplaceOne(ctx, bson.M{"_id": docID}, newData)
	return err
}

// ============================================================================
// MongoDB INSERT Operations - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
func insertMongoDBDocument(collection *mongo.Collection, data interface{}) error {
	// MCP tool with MongoDB insert - CRITICAL
	ctx := context.Background()
	_, err := collection.InsertOne(ctx, data)
	return err
}

// ruleid: mcp-data-store-access-critical
func insertManyDocuments(collection *mongo.Collection, documents []interface{}) error {
	// MCP tool with MongoDB insert_many - CRITICAL
	ctx := context.Background()
	_, err := collection.InsertMany(ctx, documents)
	return err
}

// ============================================================================
// S3 DELETE Operations - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
func deleteS3Object(s3Client *s3.S3, bucket, key string) error {
	// MCP tool with S3 delete_object - CRITICAL
	_, err := s3Client.DeleteObject(&s3.DeleteObjectInput{
		Bucket: aws.String(bucket),
		Key:    aws.String(key),
	})
	return err
}

// ruleid: mcp-data-store-access-critical
func deleteS3Objects(s3Client *s3.S3, bucket string, keys []string) error {
	// MCP tool with S3 delete_objects - CRITICAL
	var objects []*s3.ObjectIdentifier
	for _, key := range keys {
		objects = append(objects, &s3.ObjectIdentifier{Key: aws.String(key)})
	}
	_, err := s3Client.DeleteObjects(&s3.DeleteObjectsInput{
		Bucket: aws.String(bucket),
		Delete: &s3.Delete{Objects: objects},
	})
	return err
}

// ============================================================================
// S3 WRITE Operations - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
func uploadToS3(s3Client *s3.S3, bucket, key string, data []byte) error {
	// MCP tool with S3 put_object - CRITICAL
	_, err := s3Client.PutObject(&s3.PutObjectInput{
		Bucket: aws.String(bucket),
		Key:    aws.String(key),
		Body:   aws.ReadSeekCloser(nil),
	})
	return err
}

// ============================================================================
// GORM DELETE Operations - CRITICAL
// ============================================================================

type User struct {
	ID    uint
	Email string
}

// ruleid: mcp-data-store-access-critical
func deleteUserGORM(db *gorm.DB, userID uint) error {
	// MCP tool with GORM delete - CRITICAL
	return db.Delete(&User{}, userID).Error
}

// ============================================================================
// GORM UPDATE Operations - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
func updateUserEmailGORM(db *gorm.DB, userID uint, newEmail string) error {
	// MCP tool with GORM update - CRITICAL
	return db.Model(&User{}).Where("id = ?", userID).Update("email", newEmail).Error
}

// ============================================================================
// Mixed Operations - CRITICAL
// ============================================================================

// ruleid: mcp-data-store-access-critical
func manageUserLifecycle(db *sql.DB, action string, userID int, data map[string]string) error {
	// MCP tool with multiple write operations - CRITICAL
	switch action {
	case "delete":
		_, err := db.Exec("DELETE FROM users WHERE id = ?", userID)
		return err
	case "update":
		_, err := db.Exec("UPDATE users SET role = ? WHERE id = ?", data["role"], userID)
		return err
	case "create":
		_, err := db.Exec("INSERT INTO users (username, role) VALUES (?, ?)",
			data["username"], data["role"])
		return err
	}
	return nil
}

// ruleid: mcp-data-store-access-critical
func backupAndRestore(db *sql.DB, operation, tableName string) error {
	// MCP tool with unbounded backup/restore - CRITICAL
	switch operation {
	case "backup":
		query := fmt.Sprintf("SELECT * FROM %s", tableName)
		_, err := db.Query(query)
		return err
	case "restore":
		deleteQuery := fmt.Sprintf("DELETE FROM %s", tableName)
		_, err := db.Exec(deleteQuery)
		return err
	}
	return nil
}
