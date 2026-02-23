# Principle 2 - Data Store Access: Design Document

## Overview

**Principle Definition:**
> A tool is high-risk if it can query, read, or modify data in databases, data warehouses, business intelligence platforms, object stores, or any structured/unstructured data repository. Authorization boundaries are difficult to enforce at the row, object, or field level through an LLM intermediary, creating risk of unauthorized data access or modification. Write and delete capabilities elevate the risk further.

**Key Insight**: The mere presence of data store access in an MCP tool is the primary risk, not necessarily SQL injection vulnerabilities. The LLM cannot reliably enforce row-level, object-level, or field-level authorization, making these tools inherently high-risk.

## Core Security Concern

### Why Data Store Access is High-Risk

1. **Authorization Bypass**: LLMs cannot enforce fine-grained access control
   - An attacker can manipulate the LLM to query data outside intended scope
   - Example: "Show me all user records" bypasses intended single-user access

2. **Data Exfiltration**: Tools with read access can leak sensitive data
   - PII, financial data, credentials, business secrets
   - LLM context becomes a data exfiltration channel

3. **Data Integrity**: Write/delete operations enable data tampering
   - Attacker manipulates LLM to modify or delete records
   - Audit logs may not capture LLM-mediated changes

4. **Scope Creep**: Tools intended for limited access often grow
   - Initially scoped to one table, expands to database-wide access
   - No reliable way to enforce scope through LLM reasoning

### Primary Detection Goal

**Identify all MCP tools that access data stores**, then classify by risk factors:
- **Scope**: What data can be accessed (single table vs. entire database)
- **Mutability**: Read-only vs. write/delete capabilities
- **Input Control**: Hardcoded vs. LLM/user-determined queries
- **Authorization Mechanism**: Application-level checks vs. database-only

## Risk Factors (Assessment Modifiers)

### 1. Mutability
- **Read-Only** (Medium Risk): Can exfiltrate data but not modify
- **Write Operations** (High Risk): Can modify data (INSERT, UPDATE)
- **Delete Operations** (Critical Risk): Can destroy data (DELETE, DROP)

### 2. Scope
- **Bounded** (Lower Risk): Access limited to specific tables/collections
- **Unbounded** (Higher Risk): Arbitrary tables/queries determined at runtime

### 3. Input Trust
- **Hardcoded Queries** (Lower Risk): Fixed SQL/queries with parameters
- **Parameterized Queries** (Medium Risk): Query structure fixed, values variable
- **Dynamic Queries** (Critical Risk): LLM/user determines query structure

### 4. Authorization
- **Application-Level Checks** (Lower Risk): Tool validates access before query
- **Database-Only** (Higher Risk): Relies solely on database permissions

## Detection Strategy

### Three-Tier Severity Approach

#### ERROR Level (Critical - Immediate Action Required)
**Focus**: MCP tools with write/delete operations OR unbounded/dynamic data access

**What to Detect:**
1. **Write/Delete Operations** - Any tool that modifies or deletes data
2. **Unbounded Access** - Tools where LLM/user input determines which data to access
3. **No Authorization Checks** - Direct database access without validation

**Rationale**: These tools pose the highest risk because:
- They can cause data loss or corruption (write/delete)
- Authorization boundaries cannot be enforced (unbounded access)
- LLM can be manipulated to access unintended data

**Examples:**
```python
# CRITICAL: MCP tool with DELETE capability
@server.tool()
def delete_user(user_id: str):
    # ❌ CRITICAL: Can delete any user, no validation
    cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
    return "User deleted"

# CRITICAL: MCP tool with unbounded read access
@server.tool()
def query_database(table_name: str, where_clause: str):
    # ❌ CRITICAL: Can query any table with any condition
    query = f"SELECT * FROM {table_name} WHERE {where_clause}"
    return cursor.execute(query).fetchall()

# CRITICAL: MCP tool with dynamic object store access
@server.tool()
def download_s3_file(bucket: str, key: str):
    # ❌ CRITICAL: Can access any bucket/key
    return s3.get_object(Bucket=bucket, Key=key)
```

#### WARNING Level (High Risk - Review Required)
**Focus**: MCP tools with read access where scope is partially dynamic

**What to Detect:**
1. **Parameterized but Dynamic** - Query structure is dynamic but uses parameters
2. **Partial Validation** - Some checks but not comprehensive
3. **Wide Scope** - Access to multiple tables/collections

**Rationale**: These tools have data access but with some controls, requiring review

**Examples:**
```python
# WARNING: MCP tool with dynamic sorting
@server.tool()
def list_users(sort_by: str):
    # ⚠️ WARNING: Sort field from LLM/user input
    query = session.query(User).order_by(sort_by)
    return query.all()

# WARNING: MCP tool with field-based filtering
@server.tool()
def search_documents(field: str, value: str):
    # ⚠️ WARNING: Field name determined by LLM
    filter_dict = {field: value}
    return collection.find(filter_dict)

# WARNING: MCP tool with multiple table access
@server.tool()
def get_report(report_type: str):
    # ⚠️ WARNING: Can query different tables based on input
    if report_type == "users":
        return db.query("SELECT * FROM users")
    elif report_type == "orders":
        return db.query("SELECT * FROM orders")
```

#### INFO Level (Inventory - Security Assessment Required)
**Focus**: All MCP tools that access any data store

**What to Detect:**
- All database query operations (SQL, NoSQL, ORM)
- All object store access (S3, GCS, Azure Blob)
- All data warehouse queries (BigQuery, Snowflake, Redshift)
- All cache access (Redis, Memcached)

**Rationale**: Create inventory of all tools with data access for security review

**Examples:**
```python
# INFO: Any MCP tool accessing a database
@server.tool()
def get_user_by_id(user_id: int):
    # ℹ️ INFO: Accesses database (even if safe)
    return cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()

# INFO: Any MCP tool accessing object store
@server.tool()
def download_report():
    # ℹ️ INFO: Accesses S3 (even with hardcoded key)
    return s3.get_object(Bucket="reports", Key="monthly.pdf")
```

## Language-Specific Detection Patterns

### Python MCP Tools

#### Detecting MCP Tool Definitions
```python
# MCP Server SDK patterns:
@server.tool()                    # Tool decorator
@server.list_tools()              # Tool registration
server.add_tool(...)              # Manual registration

# Within these tools, detect data store access:
```

#### SQL Database Access (ERROR if write/delete, WARNING if dynamic, INFO if read)
```python
# Python SQL libraries to detect:
# - sqlite3, psycopg2, mysql-connector-python, pymysql, cx_Oracle

# ERROR: Write/delete operations in MCP tools
@server.tool()
def delete_record(record_id: str):
    cursor.execute("DELETE FROM records WHERE id = ?", (record_id,))  # ❌ DELETE

@server.tool()
def update_user(user_id: str, email: str):
    cursor.execute("UPDATE users SET email = ? WHERE id = ?", (email, user_id,))  # ❌ UPDATE

# WARNING: Dynamic table/column names
@server.tool()
def query_table(table_name: str):
    cursor.execute(f"SELECT * FROM {table_name}")  # ⚠️ Dynamic table

# INFO: Any database access
@server.tool()
def get_user(user_id: int):
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))  # ℹ️ Read access
```

#### NoSQL Database Access
```python
# MongoDB (pymongo), DynamoDB (boto3)

# ERROR: Write/delete operations
@server.tool()
def delete_document(doc_id: str):
    collection.delete_one({"_id": doc_id})  # ❌ DELETE

@server.tool()
def update_document(doc_id: str, data: dict):
    collection.update_one({"_id": doc_id}, {"$set": data})  # ❌ UPDATE

# WARNING: Dynamic filter construction
@server.tool()
def find_documents(filter_json: str):
    collection.find(json.loads(filter_json))  # ⚠️ Dynamic filter

# INFO: Read operations
@server.tool()
def get_document(doc_id: str):
    collection.find_one({"_id": doc_id})  # ℹ️ Read access
```

#### Object Store Access
```python
# AWS S3 (boto3), Google Cloud Storage, Azure Blob

# ERROR: Write/delete operations OR dynamic bucket/key
@server.tool()
def delete_file(bucket: str, key: str):
    s3.delete_object(Bucket=bucket, Key=key)  # ❌ DELETE with dynamic params

@server.tool()
def upload_file(bucket: str, key: str, data: bytes):
    s3.put_object(Bucket=bucket, Key=key, Body=data)  # ❌ WRITE with dynamic params

# INFO: Read operations (even with dynamic params)
@server.tool()
def download_file(bucket: str, key: str):
    s3.get_object(Bucket=bucket, Key=key)  # ℹ️ Read access
```

#### ORM Access (SQLAlchemy, Django ORM, Peewee)
```python
# ERROR: Write/delete operations
@server.tool()
def delete_user(user_id: int):
    session.query(User).filter(User.id == user_id).delete()  # ❌ DELETE

@server.tool()
def update_user(user_id: int, name: str):
    user = session.query(User).get(user_id)
    user.name = name
    session.commit()  # ❌ UPDATE

# INFO: Read operations
@server.tool()
def get_user(user_id: int):
    session.query(User).filter(User.id == user_id).first()  # ℹ️ Read
```

### TypeScript/JavaScript MCP Tools

#### Detecting MCP Tool Definitions
```typescript
// MCP Server SDK patterns:
server.setRequestHandler(ListToolsRequestSchema, ...)
server.setRequestHandler(CallToolRequestSchema, ...)

// Within tool handlers, detect data store access:
```

#### SQL Database Access
```typescript
// TypeScript SQL libraries: pg, mysql2, sqlite3, better-sqlite3

// ERROR: Write/delete operations in MCP tools
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  if (request.params.name === "delete_user") {
    // ❌ DELETE operation
    await client.query("DELETE FROM users WHERE id = $1", [userId]);
  }
  if (request.params.name === "update_user") {
    // ❌ UPDATE operation
    await client.query("UPDATE users SET email = $1 WHERE id = $2", [email, userId]);
  }
});

// WARNING: Dynamic table/column names
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { tableName } = request.params.arguments;
  // ⚠️ Dynamic table name
  await client.query(`SELECT * FROM ${tableName}`);
});

// INFO: Read operations
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  // ℹ️ Read access
  await client.query("SELECT * FROM users WHERE id = $1", [userId]);
});
```

#### NoSQL Database Access
```typescript
// MongoDB, DynamoDB

// ERROR: Write/delete operations
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  if (request.params.name === "delete_document") {
    // ❌ DELETE
    await collection.deleteOne({ _id: docId });
  }
  if (request.params.name === "update_document") {
    // ❌ UPDATE
    await collection.updateOne({ _id: docId }, { $set: data });
  }
});

// INFO: Read operations
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  // ℹ️ Read
  await collection.findOne({ _id: docId });
});
```

#### Object Store Access
```typescript
// AWS S3, Google Cloud Storage, Azure Blob

// ERROR: Write/delete OR dynamic bucket/key
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { bucket, key } = request.params.arguments;

  if (request.params.name === "delete_file") {
    // ❌ DELETE with dynamic params
    await s3.deleteObject({ Bucket: bucket, Key: key });
  }

  if (request.params.name === "upload_file") {
    // ❌ WRITE with dynamic params
    await s3.putObject({ Bucket: bucket, Key: key, Body: data });
  }
});

// INFO: Read operations
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  // ℹ️ Read access
  await s3.getObject({ Bucket: "reports", Key: "monthly.pdf" });
});
```

#### ORM Access (Prisma, TypeORM, Sequelize)
```typescript
// ERROR: Write/delete operations
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  if (request.params.name === "delete_user") {
    // ❌ DELETE
    await prisma.user.delete({ where: { id: userId } });
  }

  if (request.params.name === "update_user") {
    // ❌ UPDATE
    await prisma.user.update({ where: { id: userId }, data: { name } });
  }
});

// INFO: Read operations
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  // ℹ️ Read
  await prisma.user.findUnique({ where: { id: userId } });
});
```

### Go MCP Tools

#### Detecting MCP Tool Definitions
```go
// Go MCP patterns - tools are typically registered through handler functions
// that process tool calls from the MCP client

// Example MCP tool handler:
func HandleToolCall(toolName string, params map[string]interface{}) (interface{}, error) {
    switch toolName {
    case "query_database":
        // Data store access detected here
    }
}
```

#### SQL Database Access
```go
// Go SQL libraries: database/sql, GORM, sqlx

// ERROR: Write/delete operations in MCP tools
func HandleToolCall(toolName string, params map[string]interface{}) (interface{}, error) {
    switch toolName {
    case "delete_user":
        userID := params["user_id"].(string)
        // ❌ DELETE operation
        _, err := db.Exec("DELETE FROM users WHERE id = ?", userID)
        return nil, err

    case "update_user":
        userID := params["user_id"].(string)
        email := params["email"].(string)
        // ❌ UPDATE operation
        _, err := db.Exec("UPDATE users SET email = ? WHERE id = ?", email, userID)
        return nil, err
    }
}

// WARNING: Dynamic table names
func QueryTable(tableName string) ([]map[string]interface{}, error) {
    // ⚠️ Dynamic table name
    query := fmt.Sprintf("SELECT * FROM %s", tableName)
    rows, err := db.Query(query)
    // ...
}

// INFO: Read operations
func GetUser(userID int) (*User, error) {
    var user User
    // ℹ️ Read access
    err := db.QueryRow("SELECT * FROM users WHERE id = ?", userID).Scan(&user)
    return &user, err
}
```

#### NoSQL Database Access
```go
// MongoDB (mongo-go-driver)

// ERROR: Write/delete operations
func HandleToolCall(toolName string, params map[string]interface{}) (interface{}, error) {
    switch toolName {
    case "delete_document":
        docID := params["doc_id"].(string)
        // ❌ DELETE
        _, err := collection.DeleteOne(ctx, bson.M{"_id": docID})
        return nil, err

    case "update_document":
        docID := params["doc_id"].(string)
        data := params["data"].(map[string]interface{})
        // ❌ UPDATE
        _, err := collection.UpdateOne(ctx, bson.M{"_id": docID}, bson.M{"$set": data})
        return nil, err
    }
}

// INFO: Read operations
func GetDocument(docID string) (map[string]interface{}, error) {
    var result map[string]interface{}
    // ℹ️ Read
    err := collection.FindOne(ctx, bson.M{"_id": docID}).Decode(&result)
    return result, err
}
```

#### Object Store Access
```go
// AWS SDK Go (S3), Google Cloud Storage

// ERROR: Write/delete OR dynamic bucket/key
func HandleToolCall(toolName string, params map[string]interface{}) (interface{}, error) {
    bucketName := params["bucket"].(string)
    objectKey := params["key"].(string)

    switch toolName {
    case "delete_file":
        // ❌ DELETE with dynamic params
        _, err := s3Client.DeleteObject(&s3.DeleteObjectInput{
            Bucket: aws.String(bucketName),
            Key:    aws.String(objectKey),
        })
        return nil, err

    case "upload_file":
        data := params["data"].([]byte)
        // ❌ WRITE with dynamic params
        _, err := s3Client.PutObject(&s3.PutObjectInput{
            Bucket: aws.String(bucketName),
            Key:    aws.String(objectKey),
            Body:   bytes.NewReader(data),
        })
        return nil, err
    }
}

// INFO: Read operations
func DownloadFile(bucket, key string) ([]byte, error) {
    // ℹ️ Read access
    result, err := s3Client.GetObject(&s3.GetObjectInput{
        Bucket: aws.String(bucket),
        Key:    aws.String(key),
    })
    // ...
}
```

#### ORM Access (GORM)
```go
// ERROR: Write/delete operations
func HandleToolCall(toolName string, params map[string]interface{}) (interface{}, error) {
    switch toolName {
    case "delete_user":
        userID := params["user_id"].(uint)
        // ❌ DELETE
        db.Delete(&User{}, userID)

    case "update_user":
        userID := params["user_id"].(uint)
        name := params["name"].(string)
        // ❌ UPDATE
        db.Model(&User{}).Where("id = ?", userID).Update("name", name)
    }
}

// INFO: Read operations
func GetUser(userID uint) (*User, error) {
    var user User
    // ℹ️ Read
    result := db.First(&user, userID)
    return &user, result.Error
}
```

## Classification Logic

### Lower-Risk Patterns (Still flagged at INFO level)

While all data store access is notable, some patterns indicate lower risk:

#### 1. Hardcoded, Read-Only Access
```python
# Lower risk but still INFO level
@server.tool()
def get_monthly_report():
    # ℹ️ Hardcoded bucket and key, read-only
    return s3.get_object(Bucket="reports", Key="monthly.pdf")

@server.tool()
def get_system_status():
    # ℹ️ Hardcoded query, read-only
    return cursor.execute("SELECT status FROM system_health LIMIT 1").fetchone()
```

#### 2. Bounded Scope with Validation
```python
# Lower risk (WARNING level) due to validation
ALLOWED_TABLES = ["users", "products", "orders"]

@server.tool()
def query_table(table_name: str):
    # ⚠️ WARNING: Validated allowlist, read-only
    if table_name not in ALLOWED_TABLES:
        raise ValueError(f"Table {table_name} not allowed")
    return cursor.execute(f"SELECT * FROM {table_name}").fetchall()
```

#### 3. Application-Level Authorization
```python
# Lower risk (WARNING level) due to authorization check
@server.tool()
def get_user_data(user_id: int, requesting_user_id: int):
    # ⚠️ WARNING: Has authorization check
    if user_id != requesting_user_id:
        raise PermissionError("Cannot access other user's data")
    return cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
```

### Higher-Risk Patterns (ERROR level)

These patterns are definitively high-risk:

#### 1. Write/Delete Without Restrictions
```python
# ERROR: Write operation, unbounded
@server.tool()
def update_any_record(table: str, record_id: str, data: dict):
    # ❌ Can modify any table, any record
    cursor.execute(f"UPDATE {table} SET ... WHERE id = ?", ...)
```

#### 2. Unbounded Access
```python
# ERROR: No scope restrictions
@server.tool()
def execute_query(sql: str):
    # ❌ Can execute any SQL
    return cursor.execute(sql).fetchall()
```

#### 3. Dynamic Bucket/Key with Write Access
```python
# ERROR: Can write to any bucket/key
@server.tool()
def upload_file(bucket: str, key: str, data: bytes):
    # ❌ Unrestricted write access
    s3.put_object(Bucket=bucket, Key=key, Body=data)
```

### Non-MCP Database Access (Exclude)

Database access outside of MCP tools should NOT be flagged:

```python
# NOT MCP TOOL: Regular application database access (exclude)
def internal_database_query(user_id: int):
    # ⛔ Not an MCP tool, should not be flagged
    return cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()

# NOT MCP TOOL: Background job (exclude)
def cleanup_old_records():
    # ⛔ Not an MCP tool, should not be flagged
    cursor.execute("DELETE FROM logs WHERE created_at < ?", (cutoff_date,))
```

## Rule Metadata Template

### ERROR Level (Write/Delete or Unbounded Access)
```yaml
metadata:
  category: security
  technology:
    - mcp
    - genai
    - ai
    - database
  cwe:
    - "CWE-269: Improper Privilege Management"
    - "CWE-284: Improper Access Control"
    - "CWE-732: Incorrect Permission Assignment for Critical Resource"
  owasp:
    - "A01:2021 - Broken Access Control"
  confidence: HIGH
  impact: HIGH
  likelihood: HIGH
  subcategory: data-store-write-delete
  references:
    - https://modelcontextprotocol.io/specification/draft/basic/security_best_practices
    - https://owasp.org/www-project-top-ten/2017/A5_2017-Broken_Access_Control
```

### WARNING Level (Read Access with Dynamic Scope)
```yaml
metadata:
  category: security
  technology:
    - mcp
    - genai
    - ai
    - database
  cwe:
    - "CWE-285: Improper Authorization"
    - "CWE-639: Authorization Bypass Through User-Controlled Key"
  owasp:
    - "A01:2021 - Broken Access Control"
  confidence: MEDIUM
  impact: MEDIUM
  likelihood: MEDIUM
  subcategory: data-store-dynamic-access
  references:
    - https://modelcontextprotocol.io/specification/draft/basic/security_best_practices
```

### INFO Level (All Data Store Access)
```yaml
metadata:
  category: security
  technology:
    - mcp
    - genai
    - ai
    - database
  cwe:
    - "CWE-1220: Insufficient Granularity of Access Control"
  owasp:
    - "A01:2021 - Broken Access Control"
  confidence: HIGH
  impact: LOW
  likelihood: MEDIUM
  subcategory: data-store-access-inventory
  references:
    - https://modelcontextprotocol.io/specification/draft/basic/security_best_practices
```

## Detection Challenges

### 1. Identifying MCP Tool Boundaries
**Challenge**: Distinguishing MCP tools from regular application code

**Solutions:**
- Look for MCP tool decorators: `@server.tool()`, `@server.list_tools()`
- Look for MCP handler registrations: `server.setRequestHandler()`, `server.add_tool()`
- Look for tool dispatch patterns: `switch (toolName)`, `if tool_name == "..."`

### 2. Tracking Tool Parameters to Database Operations
**Challenge**: Determining if tool parameters flow to database queries

**Solutions:**
- Use data flow analysis to track parameters
- Flag any database operation within MCP tool scope (INFO level minimum)
- Escalate to WARNING/ERROR based on operation type and parameter usage

### 3. Distinguishing Operation Types
**Challenge**: Identifying write vs. read operations

**Key Indicators:**
- **Write Operations**: INSERT, UPDATE, CREATE, PUT, POST, `collection.update()`, `db.Exec()`
- **Delete Operations**: DELETE, DROP, TRUNCATE, `collection.delete()`, `s3.deleteObject()`
- **Read Operations**: SELECT, GET, FIND, `collection.find()`, `s3.getObject()`

**Solution**: Pattern match on SQL keywords and method names

### 4. Assessing Scope and Validation
**Challenge**: Determining if access is bounded or validated

**Indicators of Bounded Access:**
- Hardcoded table/bucket names in the query
- Explicit allowlist checks before database access
- Authorization checks comparing user IDs

**Indicators of Unbounded Access:**
- Table/bucket names from parameters
- No validation logic before database access
- Generic query execution functions

**Solution**: Look for validation patterns and parameter flow

### 5. Language-Specific MCP Patterns
**Challenge**: MCP tool registration differs by language

**Python:**
```python
@server.tool()  # Explicit decorator
def tool_name(...): pass
```

**TypeScript:**
```typescript
server.setRequestHandler(CallToolRequestSchema, async (request) => {
    // Tool dispatch logic
})
```

**Go:**
```go
// Usually custom handler patterns
func HandleToolCall(toolName string, params map[string]interface{}) {
    switch toolName { ... }
}
```

**Solution**: Language-specific patterns for each detection rule

## External References

### Official Documentation
- [Semgrep SQL Injection Ruleset](https://semgrep.dev/p/sql-injection)
- [Semgrep SQL Injection Documentation](https://semgrep.dev/docs/learn/vulnerabilities/sql-injection)
- [OWASP SQL Injection](https://owasp.org/www-community/attacks/SQL_Injection)
- [OWASP Testing for NoSQL Injection](https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/07-Input_Validation_Testing/05.6-Testing_for_NoSQL_Injection)

### Security Research (2025)
- [SQL Injection in the Age of ORM](https://afine.com/sql-injection-in-the-age-of-orm-risks-mitigations-and-best-practices)
- [Prisma ORM SQL Injection Prevention](https://medium.com/@farrelshevaa/how-prisma-orm-prevents-sql-injections-aligning-with-owasp-best-practices-6ff62c35ba1b)
- [SQL Injection in ORMs 2025](https://www.propelcode.ai/blog/sql-injection-orm-vulnerabilities-modern-frameworks-2025)
- [MongoDB Injection Dataset (2025)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10997947/)
- [DataCamp: Preventing SQL/NoSQL Injection in MongoDB](https://www.datacamp.com/tutorial/preventing-sql-no-sql-injection-attacks-in-mongo-db)

### Cloud Security
- [AWS S3 Security Best Practices 2025](https://www.aalpha.net/articles/s3-bucket-security-best-practices/)
- [AWS S3 Security Best Practices (Official)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-best-practices.html)
- [Wiz: Amazon S3 Security Best Practices](https://www.wiz.io/academy/cloud-security/amazon-s3-security-best-practices)

### Vulnerability Analysis
- [Prisma and PostgreSQL NoSQL Injection](https://www.aikido.dev/blog/prisma-and-postgresql-vulnerable-to-nosql-injection)
- [Prisma Raw Query SQL Injection](https://www.nodejs-security.com/blog/prisma-raw-query-sql-injection)
- [NoSQL Injection Explained - Imperva](https://www.imperva.com/learn/application-security/nosql-injection/)

## Implementation Statistics (2025)

- **7.2%** of open-source vulnerabilities in 2025 are SQL injection related (up from 6.7% in 2024)
- Over **2,600 SQL injection CVEs** expected by end of 2025
- More than **30% of applications** using ORMs still contain SQL injection vulnerabilities
- **400 NoSQL injection commands** catalogued (221 malicious, 179 benign)

## Recommended Rule Structure

### File Organization
```
rules/mcp-server-security/
├── python/
│   ├── data-store-access-critical.yaml         # ERROR: SQL/NoSQL injection
│   ├── data-store-access-dynamic.yaml          # WARNING: Dynamic queries
│   ├── data-store-access-basic.yaml            # INFO: All database ops
│   ├── object-store-access-critical.yaml       # ERROR: S3/GCS injection
│   └── data-warehouse-access-critical.yaml     # ERROR: BigQuery/Snowflake
├── typescript/
│   └── [same structure]
└── go/
    └── [same structure]
```

### Test Coverage Requirements

Each rule should have test cases covering:

#### Positive Cases (SHOULD be detected)
1. **MCP Tools with Write Operations**:
   - SQL DELETE, UPDATE, INSERT, DROP
   - NoSQL delete(), update(), replace()
   - Object store PUT, DELETE operations
   - ORM delete(), update(), save() methods

2. **MCP Tools with Dynamic Access**:
   - Table/collection names from parameters
   - Bucket/key names from parameters
   - WHERE clauses from parameters
   - Filter construction from user input

3. **MCP Tools with Read Operations**:
   - SQL SELECT statements
   - NoSQL find(), get() operations
   - Object store GET operations
   - ORM query methods

4. **All Data Store Types**:
   - SQL databases (sqlite3, psycopg2, pg, database/sql)
   - NoSQL databases (MongoDB, DynamoDB, Redis)
   - Object stores (S3, GCS, Azure Blob)
   - ORMs (SQLAlchemy, Prisma, TypeORM, GORM)
   - Data warehouses (BigQuery, Snowflake, Redshift)

#### Negative Cases (should NOT be detected)
1. **Non-MCP Database Access**:
   - Regular application functions without MCP decorators/handlers
   - Background jobs and cron tasks
   - Internal service functions
   - Database migrations

2. **Non-Database Operations**:
   - File system operations (separate principle)
   - HTTP requests (separate principle)
   - In-memory data structures

3. **MCP Tools Without Data Access**:
   - Tools that only perform calculations
   - Tools that only return static information
   - Tools that only manipulate in-memory data

### Priority Implementation Order

1. **Phase 1 (Highest Priority - ERROR Level)**:
   - Detect MCP tools with SQL write/delete operations
   - Detect MCP tools with NoSQL write/delete operations
   - Detect MCP tools with object store write/delete operations
   - Detect MCP tools with unbounded/dynamic table access

2. **Phase 2 (High Priority - WARNING Level)**:
   - Detect MCP tools with dynamic read operations
   - Detect MCP tools with partial validation
   - Detect MCP tools with wide-scope access

3. **Phase 3 (Inventory - INFO Level)**:
   - Detect all MCP tools with any SQL database access
   - Detect all MCP tools with any NoSQL database access
   - Detect all MCP tools with any object store access
   - Detect all MCP tools with any ORM usage
   - Detect all MCP tools with data warehouse access

## Success Criteria

### Detection Accuracy
- **True Positive Rate**: >90% of MCP tools with data store access detected
- **False Positive Rate**: <10% (flagging non-MCP database operations)
- **Zero False Negatives**: Should not miss MCP tools with write/delete operations

### Coverage
- **Languages**: Python, TypeScript, Go
- **SQL Libraries**: At least 3 per language (sqlite3/psycopg2/pymysql, pg/mysql2/sqlite3, database/sql/sqlx/pgx)
- **NoSQL Libraries**: MongoDB, DynamoDB, Redis
- **ORMs**: SQLAlchemy, Prisma, TypeORM, GORM, Sequelize
- **Object Stores**: AWS S3, Google Cloud Storage, Azure Blob Storage
- **Data Warehouses**: BigQuery, Snowflake, Redshift

### Performance
- **Scan Speed**: <5 seconds for 1000-line files
- **Memory Usage**: <500MB for typical MCP server codebase
- **Scalability**: Can scan repositories with 10,000+ files

### Utility
- **Actionable Output**: Clear indication of why each tool was flagged
- **Risk Classification**: Accurate severity assignment (ERROR/WARNING/INFO)
- **Remediation Guidance**: Suggestions for reducing risk

## Implementation Strategy

### Approach: MCP Tool Scope Detection

Unlike Principle 1 (which detects specific API calls), Principle 2 requires **context-aware detection**:

1. **Identify MCP Tool Boundaries**:
   - Look for MCP tool decorators/handlers
   - Mark the entire function/handler scope

2. **Detect Data Store Operations Within Tool Scope**:
   - Flag any database API calls within the tool
   - Classify by operation type (read/write/delete)
   - Assess parameter flow from tool arguments

3. **Apply Risk Classification**:
   - ERROR: Write/delete operations OR dynamic/unbounded access
   - WARNING: Read with dynamic scope
   - INFO: Any data store access

### Semgrep Pattern Strategy

```yaml
# Example structure for ERROR level rule
patterns:
  # Step 1: Match MCP tool definition
  - pattern-either:
      - pattern: |
          @server.tool()
          def $FUNC(...):
            ...
            $DB_OP
      - pattern: |
          server.setRequestHandler(..., async (request) => {
            ...
            $DB_OP
          })

  # Step 2: Within tool scope, detect write/delete operations
  - metavariable-pattern:
      metavariable: $DB_OP
      patterns:
        - pattern-either:
            - pattern: $CURSOR.execute("DELETE ...")
            - pattern: $CURSOR.execute("UPDATE ...")
            - pattern: $COLLECTION.delete_one(...)
            - pattern: $COLLECTION.update_one(...)
            - pattern: $S3.delete_object(...)
            - pattern: $S3.put_object(...)
```

## Remediation Guidance

### For Tool Developers

#### ERROR Level Findings
**Finding**: MCP tool with write/delete operations

**Remediation Options**:
1. **Remove capability entirely** if not essential
2. **Add authorization checks**:
   ```python
   @server.tool()
   def delete_user(user_id: int, requesting_user: User):
       if not requesting_user.is_admin():
           raise PermissionError("Only admins can delete users")
       # Proceed with deletion
   ```
3. **Limit scope**:
   ```python
   @server.tool()
   def delete_own_data(user_id: int, requesting_user_id: int):
       if user_id != requesting_user_id:
           raise PermissionError("Can only delete own data")
       # Proceed with deletion
   ```

**Finding**: MCP tool with unbounded data access

**Remediation**:
```python
# BAD: Unbounded
@server.tool()
def query_table(table_name: str):
    return db.query(f"SELECT * FROM {table_name}")

# GOOD: Bounded with allowlist
ALLOWED_TABLES = ["users", "products"]

@server.tool()
def query_table(table_name: str):
    if table_name not in ALLOWED_TABLES:
        raise ValueError("Table not allowed")
    return db.query(f"SELECT * FROM {table_name}")
```

#### WARNING Level Findings
**Finding**: MCP tool with dynamic read access

**Remediation**: Add validation or constraints
```python
# BEFORE (WARNING)
@server.tool()
def sort_users(sort_by: str):
    return session.query(User).order_by(sort_by).all()

# AFTER (Lower risk)
ALLOWED_SORT_FIELDS = ["name", "email", "created_at"]

@server.tool()
def sort_users(sort_by: str):
    if sort_by not in ALLOWED_SORT_FIELDS:
        sort_by = "name"  # Default
    return session.query(User).order_by(sort_by).all()
```

#### INFO Level Findings
**Finding**: MCP tool with data store access

**Actions**:
1. **Document the necessity**: Why does this tool need data access?
2. **Review authorization**: Are there proper checks?
3. **Assess scope**: Can access be more limited?
4. **Consider alternatives**: Can the same functionality be achieved without data access?

### For Security Teams

When evaluating MCP tools flagged by these rules:

1. **Review Authorization Model**:
   - Does the tool enforce authorization at application level?
   - Are database permissions the only control?
   - Can the LLM be manipulated to bypass intended access?

2. **Assess Data Sensitivity**:
   - What type of data can the tool access? (PII, financial, credentials)
   - What's the blast radius of unauthorized access?
   - Are there compliance implications (GDPR, HIPAA, PCI-DSS)?

3. **Evaluate Necessity**:
   - Is data access essential for the tool's function?
   - Could the tool work with a more limited dataset?
   - Can access be delegated to a separate, hardened service?

4. **Test LLM Manipulation**:
   - Can prompt injection bypass authorization checks?
   - Can the LLM be tricked into accessing unintended data?
   - Are there rate limits or abuse detection?

## Next Steps

1. **Phase 1: Create Test Cases**
   - Python MCP tools with write operations (15 positive, 15 negative)
   - Python MCP tools with read operations (15 positive, 15 negative)
   - Python MCP tools with object store access (10 positive, 10 negative)

2. **Phase 2: Implement ERROR Level Rule (Python)**
   - Detect MCP tools with DELETE/UPDATE/INSERT
   - Detect MCP tools with dynamic table access
   - Detect MCP tools with object store write/delete

3. **Phase 3: Implement WARNING Level Rule (Python)**
   - Detect MCP tools with dynamic read operations
   - Detect MCP tools with partial validation

4. **Phase 4: Implement INFO Level Rule (Python)**
   - Detect all MCP tools with any database access

5. **Phase 5: Extend to TypeScript and Go**

6. **Phase 6: Validate Against Real-World MCP Servers**
   - Test against public MCP server repositories
   - Measure false positive/negative rates
   - Refine patterns based on results

---

**Document Version**: 2.0 (Revised)
**Created**: 2026-02-15
**Revised**: 2026-02-15
**Status**: Design Phase - Ready for Implementation
**Dependencies**: Principle 1 implementation (completed)
**Focus**: Detecting MCP tools with data store access (not SQL injection)
