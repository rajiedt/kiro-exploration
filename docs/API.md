# API Reference

Technical reference for the Python Learning Repository web application endpoints and functionality.

## Application Overview

The Flask web application provides a subscription-based access system for Python learning materials with the following core components:

- **Authentication**: Email-based subscription with token generation
- **Session Management**: Server-side session handling
- **Database**: SQLite for subscriber data persistence
- **Security**: SHA256 token hashing and validation

## Database Schema

### Subscribers Table

```sql
CREATE TABLE subscribers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE NOT NULL,
    access_token TEXT UNIQUE NOT NULL,
    subscribed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT 1
);
```

**Fields:**
- `id`: Auto-incrementing primary key
- `email`: Unique subscriber email address
- `access_token`: SHA256 hashed access token (32 characters)
- `subscribed_at`: Subscription timestamp
- `is_active`: Boolean flag for account status

## API Endpoints

### Public Routes

#### `GET /`
**Home Page**
- **Description**: Landing page with subscription form
- **Template**: `templates/index.html`
- **Authentication**: None required
- **Response**: HTML subscription form

#### `POST /subscribe`
**Email Subscription**
- **Description**: Process email subscription and generate access token
- **Parameters**:
  - `email` (form data): Valid email address
- **Validation**: Email format validation using regex
- **Response**: 
  - Success: Redirect to `/tutorial` with session
  - Error: Redirect to `/` with flash message
- **Side Effects**: 
  - Creates database entry
  - Generates unique access token
  - Sets session variables

#### `GET /access`
**Token Access Page**
- **Description**: Login page for existing subscribers
- **Template**: `templates/access.html`
- **Authentication**: None required
- **Response**: HTML token input form

#### `POST /verify`
**Token Verification**
- **Description**: Verify access token and establish session
- **Parameters**:
  - `token` (form data): 32-character access token
- **Validation**: Token existence and validity check
- **Response**:
  - Success: Redirect to `/tutorial` with session
  - Error: Redirect to `/access` with flash message

### Protected Routes

All protected routes require valid session with `access_token`.

#### `GET /tutorial`
**Tutorial Dashboard**
- **Description**: Main tutorial homepage after authentication
- **Template**: `templates/tutorial.html`
- **Authentication**: Required (session-based)
- **Features**:
  - Displays user email
  - Shows access token for future reference
  - Navigation to concepts and exercises

#### `GET /concepts`
**Python Concepts Guide**
- **Description**: Overview of Python concepts covered
- **Template**: `templates/concepts.html`
- **Authentication**: Required
- **Content**: Structured guide to 20 Python concepts

#### `GET /exercises`
**Practice Exercises Guide**
- **Description**: Detailed guide to 6 practice exercises
- **Template**: `templates/exercises.html`
- **Authentication**: Required
- **Content**: Exercise descriptions and learning objectives

#### `GET /logout`
**Session Logout**
- **Description**: Clear session and logout user
- **Authentication**: None required (but clears session)
- **Response**: Redirect to `/` with flash message
- **Side Effects**: Clears all session data

## Security Implementation

### Token Generation
```python
def generate_access_token(email):
    return hashlib.sha256(f"{email}{secrets.token_hex(16)}".encode()).hexdigest()[:32]
```

**Security Features:**
- Combines email with random hex string
- SHA256 hashing for token generation
- 32-character token length
- Cryptographically secure random generation

### Email Validation
```python
def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None
```

### Session Management
- Server-side sessions using Flask's session system
- Session data includes `access_token` and `email`
- Automatic session validation on protected routes
- Session clearing on logout

## Error Handling

### Flash Message Categories
- `success`: Successful operations (green styling)
- `error`: Error conditions (red styling)  
- `info`: Informational messages (blue styling)

### Common Error Scenarios
1. **Invalid Email Format**: Returns to subscription form with error
2. **Duplicate Email**: Returns existing access token
3. **Invalid Token**: Returns to access form with error
4. **Expired Session**: Redirects to home with error message
5. **Database Errors**: Graceful handling with user-friendly messages

## Database Operations

### Core Functions

#### `init_db()`
- Creates database tables if they don't exist
- Called automatically on application startup
- Safe to run multiple times (uses `IF NOT EXISTS`)

#### `add_subscriber(email)`
- Validates email format
- Generates unique access token
- Handles duplicate email scenarios
- Returns access token or None on error

#### `verify_access_token(token)`
- Validates token against database
- Checks account active status
- Returns associated email or None

## Configuration

### Flask Configuration
```python
app.secret_key = secrets.token_hex(16)  # Auto-generated secret key
```

### Database Configuration
- **Development**: SQLite (`subscribers.db`)
- **Production**: Configurable via environment variables

## Response Formats

### HTML Responses
All endpoints return HTML responses using Jinja2 templates with:
- Base template inheritance (`templates/base.html`)
- Responsive CSS styling
- Flash message integration
- Session-aware navigation

### Redirect Responses
- `302 Found`: Standard redirects after form submissions
- Includes flash messages for user feedback
- Maintains session state across redirects

## Rate Limiting & Security

### Current Implementation
- No explicit rate limiting (suitable for educational use)
- CSRF protection through Flask's built-in session management
- SQL injection protection via parameterized queries

### Production Recommendations
- Implement rate limiting for subscription endpoint
- Add CSRF tokens for forms
- Use HTTPS in production
- Configure proper database permissions
- Add logging for security events

## Integration Points

### Template Variables
Templates receive these context variables:
- `session`: Flask session object
- `get_flashed_messages()`: Flash message function
- Route-specific variables (email, etc.)

### Static Files
- CSS styling embedded in base template
- No external JavaScript dependencies
- Responsive design for mobile compatibility

## Monitoring & Logging

### Current Logging
- Flask development server logs to console
- Database operations use basic error handling
- Flash messages provide user feedback

### Production Logging Recommendations
- Configure structured logging
- Log authentication events
- Monitor database performance
- Track subscription metrics