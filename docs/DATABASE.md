# Database Configuration Guide

The Python Tutorial application supports multiple database backends through a unified abstraction layer. You can easily switch between SQLite, MySQL, and PostgreSQL without changing your application code.

## Supported Databases

### 1. SQLite (Default)
- **Best for**: Development, small deployments, single-user scenarios
- **Pros**: Zero configuration, no server required, portable
- **Cons**: Limited concurrent access, not suitable for high traffic

### 2. MySQL
- **Best for**: Production deployments, high traffic applications
- **Pros**: Excellent performance, wide hosting support, mature ecosystem
- **Cons**: Requires server setup and maintenance

### 3. PostgreSQL
- **Best for**: Production deployments, complex queries, data integrity
- **Pros**: Advanced features, excellent standards compliance, robust
- **Cons**: Requires server setup, slightly more complex configuration

## Quick Setup

### Using SQLite (Default - No Setup Required)
```bash
# SQLite works out of the box
python app_new.py
```

### Using MySQL
```bash
# 1. Install MySQL driver
pip install -r requirements-mysql.txt

# 2. Set environment variables
export DATABASE_TYPE=mysql
export MYSQL_HOST=localhost
export MYSQL_DATABASE=python_tutorial
export MYSQL_USER=your_user
export MYSQL_PASSWORD=your_password

# 3. Setup database
python database_setup.py --setup mysql

# 4. Run application
python app_new.py
```

### Using PostgreSQL
```bash
# 1. Install PostgreSQL driver
pip install -r requirements-postgresql.txt

# 2. Set environment variables
export DATABASE_TYPE=postgresql
export POSTGRES_HOST=localhost
export POSTGRES_DATABASE=python_tutorial
export POSTGRES_USER=your_user
export POSTGRES_PASSWORD=your_password

# 3. Setup database
python database_setup.py --setup postgresql

# 4. Run application
python app_new.py
```

## Interactive Setup

For easy configuration, use the interactive setup tool:

```bash
python database_setup.py --interactive
```

This will guide you through:
1. Selecting database type
2. Entering connection details
3. Testing the connection
4. Setting up tables
5. Providing environment variable configuration

## Environment Variables

### SQLite Configuration
```bash
DATABASE_TYPE=sqlite
SQLITE_DATABASE=subscribers.db
```

### MySQL Configuration
```bash
DATABASE_TYPE=mysql
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_DATABASE=python_tutorial
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_CHARSET=utf8mb4
MYSQL_COLLATION=utf8mb4_unicode_ci
```

### PostgreSQL Configuration
```bash
DATABASE_TYPE=postgresql
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_DATABASE=python_tutorial
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_password
POSTGRES_SSLMODE=prefer
```

## Database Management Commands

### Setup Database Tables
```bash
# Setup SQLite
python database_setup.py --setup sqlite

# Setup MySQL
python database_setup.py --setup mysql

# Setup PostgreSQL
python database_setup.py --setup postgresql
```

### Test Database Connection
```bash
# Test SQLite
python database_setup.py --test sqlite

# Test MySQL
python database_setup.py --test mysql

# Test PostgreSQL
python database_setup.py --test postgresql
```

### Migrate Data Between Databases
```bash
# Migrate from SQLite to MySQL
python database_setup.py --migrate sqlite mysql

# Migrate from MySQL to PostgreSQL
python database_setup.py --migrate mysql postgresql

# Migrate from PostgreSQL to SQLite
python database_setup.py --migrate postgresql sqlite
```

## Database Schema

All database backends use the same schema:

```sql
-- Subscribers table
CREATE TABLE subscribers (
    id INTEGER/SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    access_token VARCHAR(32) UNIQUE NOT NULL,
    subscribed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE
);

-- Indexes for performance
CREATE INDEX idx_email ON subscribers(email);
CREATE INDEX idx_access_token ON subscribers(access_token);
```

## Production Considerations

### SQLite
- Use WAL mode for better concurrent access
- Regular backups of the database file
- Consider file permissions and location

### MySQL
- Configure connection pooling
- Set up regular backups with mysqldump
- Monitor performance and optimize queries
- Use InnoDB engine for ACID compliance

### PostgreSQL
- Configure connection pooling (pgbouncer)
- Set up regular backups with pg_dump
- Monitor performance with pg_stat_statements
- Consider read replicas for high traffic

## Connection Pooling

For production deployments, consider implementing connection pooling:

### MySQL with Connection Pooling
```python
# In your production configuration
MYSQL_CONFIG = {
    'host': 'localhost',
    'database': 'python_tutorial',
    'user': 'app_user',
    'password': 'secure_password',
    'pool_name': 'tutorial_pool',
    'pool_size': 10,
    'pool_reset_session': True
}
```

### PostgreSQL with Connection Pooling
```python
# Use pgbouncer or implement application-level pooling
POSTGRES_CONFIG = {
    'host': 'localhost',
    'database': 'python_tutorial',
    'user': 'app_user',
    'password': 'secure_password',
    'minconn': 1,
    'maxconn': 10
}
```

## Backup Strategies

### SQLite Backup
```bash
# Simple file copy
cp subscribers.db subscribers_backup_$(date +%Y%m%d).db

# Using SQLite backup command
sqlite3 subscribers.db ".backup subscribers_backup.db"
```

### MySQL Backup
```bash
# Full database backup
mysqldump -u username -p python_tutorial > backup_$(date +%Y%m%d).sql

# Compressed backup
mysqldump -u username -p python_tutorial | gzip > backup_$(date +%Y%m%d).sql.gz
```

### PostgreSQL Backup
```bash
# Full database backup
pg_dump python_tutorial > backup_$(date +%Y%m%d).sql

# Compressed backup
pg_dump python_tutorial | gzip > backup_$(date +%Y%m%d).sql.gz
```

## Troubleshooting

### Common Issues

**Connection Refused:**
- Check if database server is running
- Verify host and port settings
- Check firewall rules

**Authentication Failed:**
- Verify username and password
- Check user permissions
- Ensure user can connect from application host

**Database Not Found:**
- Create database manually or use setup script
- Check database name spelling
- Verify user has access to the database

**Import Errors:**
- Install required database drivers
- Check Python version compatibility
- Verify virtual environment activation

### Debug Mode

Enable debug logging to troubleshoot issues:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Health Check

Use the built-in health check endpoint:

```bash
curl http://localhost:5000/health
```

This will test database connectivity and return system status.

## Performance Optimization

### Database-Specific Optimizations

**SQLite:**
- Enable WAL mode: `PRAGMA journal_mode=WAL;`
- Increase cache size: `PRAGMA cache_size=10000;`
- Use prepared statements

**MySQL:**
- Configure InnoDB buffer pool size
- Use appropriate indexes
- Monitor slow query log

**PostgreSQL:**
- Configure shared_buffers and work_mem
- Use EXPLAIN ANALYZE for query optimization
- Monitor with pg_stat_statements

### Application-Level Optimizations

- Use connection pooling
- Implement query result caching
- Batch database operations
- Use database-specific features (e.g., UPSERT)

## Security Considerations

### Database Security

**All Databases:**
- Use strong passwords
- Limit user permissions
- Enable SSL/TLS connections
- Regular security updates

**MySQL:**
- Disable remote root access
- Use mysql_secure_installation
- Configure SSL certificates

**PostgreSQL:**
- Configure pg_hba.conf properly
- Use SSL connections
- Enable logging for security events

### Application Security

- Use parameterized queries (already implemented)
- Validate all input data
- Implement rate limiting
- Monitor for suspicious activity
- Regular security audits