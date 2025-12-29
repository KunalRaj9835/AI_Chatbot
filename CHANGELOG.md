# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] - 2025-12-26

### Added
- **User Authentication System**
  - User registration with email and password
  - Secure login/logout functionality
  - Password hashing with Werkzeug PBKDF2 SHA256
  - Flask-Login session management
  - Beautiful login and registration pages

- **Database Integration**
  - SQLAlchemy ORM with SQLite
  - User model with authentication fields
  - Conversation model for chat sessions
  - Message model for storing chat history
  - Automatic database creation on first run

- **Conversation Management**
  - Save conversations to database
  - Load previous conversations
  - Delete unwanted conversations
  - Auto-generate conversation titles
  - Sidebar with recent conversations list
  - Switch between multiple chat sessions

- **Security Features**
  - Input validation for all user inputs
  - XSS protection with Bleach HTML sanitization
  - Rate limiting (30 requests/minute per IP)
  - SQL injection prevention via ORM
  - Secure session management

- **Logging System**
  - Comprehensive logging with rotating file handlers
  - Separate logs for app, chat, auth, and errors
  - Log file rotation (5MB max, 5 backups)
  - Structured logging functions for different event types

- **UI Enhancements**
  - User profile display in sidebar
  - Character counter on message input (4000 max)
  - Mobile-responsive sidebar toggle
  - Conversation delete buttons
  - Enhanced error pages
  - Visual feedback for active conversations

### Changed
- Updated Flask app structure for authentication
- Enhanced frontend JavaScript for conversation management
- Improved CSS with user profile and conversation styles
- Updated README with comprehensive documentation
- Enhanced QUICKSTART guide with auth instructions

### Fixed
- Session persistence across page reloads
- Mobile menu overlay behavior
- API error handling and user feedback

## [1.0.0] - 2025-12-24

### Added
- Initial release with core chatbot functionality
- Modern ChatGPT-style UI with dark theme
- Groq API integration (LLaMA 3.3-70B)
- Google Gemini API integration
- Conversation memory system
- Real-time chat interface
- Quick suggestion buttons
- Code syntax highlighting
- Mobile-responsive design
- Environment variable configuration
- Run scripts for easy startup (run.bat, run.ps1)

### Core Features
- Flask web server
- AI agent orchestration
- LLM prompt management
- Basic chat functionality
- Message formatting (markdown-like)
- Typing indicators
- New chat/clear functionality

---

## Version Numbering

- **Major version (X.0.0)**: Incompatible API changes or major feature additions
- **Minor version (0.X.0)**: New features in a backward-compatible manner
- **Patch version (0.0.X)**: Backward-compatible bug fixes

---

## Legend

- `Added`: New features
- `Changed`: Changes in existing functionality
- `Deprecated`: Soon-to-be removed features
- `Removed`: Removed features
- `Fixed`: Bug fixes
- `Security`: Security improvements
