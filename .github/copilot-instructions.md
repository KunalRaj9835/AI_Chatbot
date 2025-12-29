# Copilot Instructions for This Project

## Project Overview
This project is a full-stack AI chatbot with user authentication, conversation persistence, and security features:

- **Frontend**: Flask-based web application with modern ChatGPT-style UI
  - `frontend/app.py`: Flask server with authentication, API routes, and database integration
  - `frontend/templates/`: HTML templates (index, login, register, error pages)
  - `frontend/static/css/style.css`: Responsive dark theme styling
  - `frontend/static/js/app.js`: Frontend logic for chat, conversations, and API calls

- **AI Logic**: LLM integration and conversation management
  - `ai/agent.py`: AI agent orchestration and decision-making
  - `ai/llm.py`: LLM API integration (Groq/Gemini)
  - `ai/prompts.py`: System and task-specific prompts
  - `ai/memory.py`: Conversation memory management

- **Database Models**: SQLAlchemy ORM models
  - `models/database.py`: User, Conversation, Message models with relationships
  - SQLite database stored in `data/chatbot.db`

- **Security & Utilities**:
  - `utils/validators.py`: Input validation, sanitization, and rate limiting
  - `utils/logger.py`: Comprehensive logging system with rotating file handlers

- **Configuration**:
  - `config/settings.py`: API keys and application settings
  - `.env`: Environment variables (API keys, secrets)

## Developer Workflows

### Setting Up the Environment
1. Create virtual environment:
   ```bash
   python -m venv venv
   ```
2. Activate virtual environment:
   ```bash
   .\venv\Scripts\activate  # Windows
   source venv/bin/activate # Linux/Mac
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set up environment variables:
   - Copy `.env.example` to `.env`
   - Add your Groq and Gemini API keys

### Running the Application
1. Set PYTHONPATH:
   ```bash
   set PYTHONPATH=.              # Windows CMD
   $env:PYTHONPATH = "."         # PowerShell
   export PYTHONPATH=.           # Linux/Mac
   ```
2. Start the Flask server:
   ```bash
   python frontend/app.py
   ```
3. Open browser at `http://127.0.0.1:5000`
4. Register a new account and start chatting

### Database Management
- Database is auto-created on first run in `data/chatbot.db`
- To reset: delete `data/chatbot.db` and restart the app
- Migrations: Currently manual (delete DB to reset schema)

### Logging
- All logs stored in `logs/` directory
- Log files: `app.log`, `chat.log`, `auth.log`, `error.log`
- Rotating file handlers (5MB max, 5 backups)

## Project-Specific Conventions

### Authentication
- All routes except `/login` and `/register` require authentication
- Use `@login_required` decorator for protected routes
- Passwords are hashed using Werkzeug's `generate_password_hash`
- Session management via Flask-Login

### API Routes
- `/chat` (POST): Send message, get AI response, save to database
- `/conversations` (GET): List user's conversations
- `/conversation/<id>` (GET): Load specific conversation
- `/conversation/<id>` (DELETE): Delete conversation
- `/clear` (POST): Clear current session

### Input Validation
- All user inputs MUST be validated using `utils/validators.py`
- Use `sanitize_input()` for text sanitization (XSS protection)
- Use `validate_message()` for chat messages
- Rate limiting: 30 requests/minute via `@rate_limit` decorator

### Conversation Management
- Each user has multiple conversations
- Each conversation has multiple messages (user/assistant pairs)
- Conversations auto-titled from first message
- Messages saved with timestamps and role

## Key Integration Points

### Frontend ↔ Backend
- API calls from `app.js` to Flask routes in `frontend/app.py`
- JSON responses for all API endpoints
- Error handling with proper HTTP status codes

### Backend ↔ AI
- `frontend/app.py` calls `AIAgent.run()` from `ai/agent.py`
- `agent.py` uses `ai/llm.py` for LLM API calls
- Memory managed in `ai/memory.py` (conversation context)

### Backend ↔ Database
- SQLAlchemy ORM for all database operations
- Models defined in `models/database.py`
- Relationships: User → Conversations → Messages

### Security Layers
1. Input validation (`utils/validators.py`)
2. HTML sanitization (Bleach)
3. Rate limiting (IP-based)
4. Password hashing (Werkzeug)
5. SQL injection prevention (SQLAlchemy ORM)

## Code Examples

### Adding a Protected Route
```python
@app.route('/new-feature', methods=['POST'])
@login_required
@rate_limit(max_requests=10, window_seconds=60)
def new_feature():
    data = request.get_json()
    user_input = sanitize_input(data.get('input', ''))
    
    # Your logic here
    
    log_app(f"User {current_user.id} accessed new feature")
    return jsonify({'status': 'success'})
```

### Creating a New Database Model
```python
class NewModel(db.Model):
    __tablename__ = 'new_model'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    data = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    user = db.relationship('User', backref='new_models')
```

### Validating User Input
```python
from utils.validators import sanitize_input, validate_message

user_text = sanitize_input(request.form.get('text'))
valid, errors = validate_message(user_text)

if not valid:
    return jsonify({'error': errors[0]}), 400
```

## Architecture Notes

### Database Schema
- **Users**: Authentication and profile data
- **Conversations**: Chat sessions linked to users
- **Messages**: Individual messages linked to conversations

### Security Best Practices
- NEVER store passwords in plain text
- ALWAYS sanitize user inputs
- ALWAYS use parameterized queries (ORM handles this)
- Rate limit all user-facing endpoints
- Log authentication events for security auditing

### Performance Considerations
- Database queries optimized with indexes
- Conversation list limited to 20 most recent
- Message history loaded on-demand
- Static files cached by browser

## Notes
- Follow existing folder structure and naming conventions
- Document any new modules or significant changes in this file
- Keep security features consistent across all routes
- Test authentication flows thoroughly
- Monitor logs for errors and security events