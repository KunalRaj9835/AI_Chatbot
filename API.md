# API Documentation

This document describes all available API endpoints in the AI Chatbot application.

## Base URL

```
http://127.0.0.1:5000
```

## Authentication

Most endpoints require authentication. Users must be logged in to access protected routes.

### Headers

```
Content-Type: application/json
```

### Session Cookies

Authentication is handled via Flask session cookies. After successful login, the session cookie is automatically included in requests.

---

## Endpoints

### Authentication Endpoints

#### Register New User

Create a new user account.

**Endpoint:** `POST /register`

**Authentication:** Not required

**Request Body (Form Data):**
```json
{
  "username": "string (3-20 chars, alphanumeric)",
  "email": "string (valid email)",
  "password": "string (min 8 chars, uppercase, lowercase, number)",
  "confirm_password": "string (must match password)"
}
```

**Success Response (302):**
- Redirects to `/login`
- Flash message: "Registration successful! Please log in."

**Error Response (200 with errors):**
```json
{
  "errors": [
    "Username must be between 3 and 20 characters",
    "Email already registered"
  ]
}
```

**Validation Rules:**
- Username: 3-20 characters, alphanumeric only
- Email: Valid email format, unique
- Password: Min 8 chars, 1 uppercase, 1 lowercase, 1 number
- Passwords must match

---

#### Login

Authenticate user and create session.

**Endpoint:** `POST /login`

**Authentication:** Not required

**Request Body (Form Data):**
```json
{
  "username": "string",
  "password": "string"
}
```

**Success Response (302):**
- Redirects to `/` or `next` parameter
- Sets session cookie
- Updates `last_login` timestamp

**Error Response (200):**
- Flash message: "Invalid username or password"

---

#### Logout

End user session.

**Endpoint:** `GET /logout`

**Authentication:** Required

**Success Response (302):**
- Redirects to `/login`
- Flash message: "You have been logged out."
- Clears session cookie

---

### Chat Endpoints

#### Send Message

Send a chat message and receive AI response.

**Endpoint:** `POST /chat`

**Authentication:** Required

**Rate Limit:** 30 requests/minute

**Request Body:**
```json
{
  "message": "string (1-4000 chars)",
  "conversation_id": "integer (optional)"
}
```

**Success Response (200):**
```json
{
  "reply": "AI response text",
  "conversation_id": 123
}
```

**Error Responses:**

**400 Bad Request:**
```json
{
  "error": "Message cannot be empty"
}
```

**401 Unauthorized:**
- Redirects to `/login`

**429 Too Many Requests:**
```json
{
  "error": "Too many requests. Please wait a moment."
}
```

**500 Internal Server Error:**
```json
{
  "error": "An error occurred. Please try again."
}
```

---

#### Clear Current Session

Clear the AI agent's memory for current session.

**Endpoint:** `POST /clear`

**Authentication:** Required

**Request Body:**
```json
{}
```

**Success Response (200):**
```json
{
  "status": "success"
}
```

---

### Conversation Endpoints

#### Get All Conversations

Retrieve user's conversation list (20 most recent).

**Endpoint:** `GET /conversations`

**Authentication:** Required

**Success Response (200):**
```json
[
  {
    "id": 1,
    "title": "How does AI work?",
    "updated_at": "2025-12-26T10:30:00"
  },
  {
    "id": 2,
    "title": "Python coding help",
    "updated_at": "2025-12-25T15:20:00"
  }
]
```

**Response Fields:**
- `id`: Conversation unique identifier
- `title`: Auto-generated from first message (max 50 chars)
- `updated_at`: ISO 8601 timestamp of last message

---

#### Get Conversation Details

Load a specific conversation with all messages.

**Endpoint:** `GET /conversation/<conversation_id>`

**Authentication:** Required

**URL Parameters:**
- `conversation_id`: Integer

**Success Response (200):**
```json
{
  "id": 1,
  "title": "How does AI work?",
  "messages": [
    {
      "role": "user",
      "content": "Explain how AI works"
    },
    {
      "role": "assistant",
      "content": "AI works by..."
    }
  ]
}
```

**Error Responses:**

**403 Forbidden:**
```json
{
  "error": "Unauthorized"
}
```

**404 Not Found:**
- Conversation doesn't exist

---

#### Delete Conversation

Remove a conversation and all its messages.

**Endpoint:** `DELETE /conversation/<conversation_id>`

**Authentication:** Required

**URL Parameters:**
- `conversation_id`: Integer

**Success Response (200):**
```json
{
  "status": "success"
}
```

**Error Responses:**

**403 Forbidden:**
```json
{
  "error": "Unauthorized"
}
```

**404 Not Found:**
- Conversation doesn't exist

---

### Page Routes

#### Home Page

Main chat interface.

**Endpoint:** `GET /`

**Authentication:** Required

**Response:** HTML page with chat UI

---

#### Login Page

User login form.

**Endpoint:** `GET /login`

**Authentication:** Not required

**Response:** HTML login form

---

#### Registration Page

User registration form.

**Endpoint:** `GET /register`

**Authentication:** Not required

**Response:** HTML registration form

---

## Error Codes

| Code | Meaning |
|------|---------|
| 200 | Success |
| 302 | Redirect |
| 400 | Bad Request - Invalid input |
| 401 | Unauthorized - Login required |
| 403 | Forbidden - Access denied |
| 404 | Not Found - Resource doesn't exist |
| 429 | Too Many Requests - Rate limit exceeded |
| 500 | Internal Server Error |

---

## Rate Limiting

All authenticated endpoints are rate-limited to:
- **30 requests per minute** per IP address

When rate limit is exceeded:
```json
{
  "error": "Too many requests. Please wait a moment and try again."
}
```

---

## Data Models

### User
```python
{
  "id": int,
  "username": str (3-20 chars),
  "email": str,
  "password_hash": str,
  "created_at": datetime,
  "last_login": datetime
}
```

### Conversation
```python
{
  "id": int,
  "user_id": int,
  "title": str (max 50 chars),
  "created_at": datetime,
  "updated_at": datetime
}
```

### Message
```python
{
  "id": int,
  "conversation_id": int,
  "role": str ("user" or "assistant"),
  "content": str (max 4000 chars),
  "created_at": datetime
}
```

---

## Security

### Input Sanitization
All text inputs are sanitized using Bleach to prevent XSS attacks.

### Password Security
- Passwords are hashed using Werkzeug's PBKDF2 SHA256
- Passwords are never stored in plain text
- Minimum 8 characters required

### Session Security
- Secure session cookies with secret key
- HTTPOnly cookies (when in production)
- Session timeout on logout

### SQL Injection Prevention
- All database queries use SQLAlchemy ORM
- Parameterized queries only

---

## Examples

### JavaScript Fetch Examples

#### Register User
```javascript
const registerUser = async (username, email, password) => {
  const formData = new FormData();
  formData.append('username', username);
  formData.append('email', email);
  formData.append('password', password);
  formData.append('confirm_password', password);
  
  const response = await fetch('/register', {
    method: 'POST',
    body: formData
  });
  
  return response;
};
```

#### Send Chat Message
```javascript
const sendMessage = async (message, conversationId = null) => {
  const response = await fetch('/chat', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      message: message,
      conversation_id: conversationId
    })
  });
  
  const data = await response.json();
  return data;
};
```

#### Load Conversation
```javascript
const loadConversation = async (conversationId) => {
  const response = await fetch(`/conversation/${conversationId}`);
  const data = await response.json();
  return data;
};
```

#### Delete Conversation
```javascript
const deleteConversation = async (conversationId) => {
  const response = await fetch(`/conversation/${conversationId}`, {
    method: 'DELETE'
  });
  
  const data = await response.json();
  return data;
};
```

---

## Changelog

### Version 2.0.0
- Added authentication endpoints
- Added conversation management endpoints
- Added rate limiting
- Enhanced security features

### Version 1.0.0
- Initial API with basic chat functionality
