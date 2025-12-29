# 🤖 AI Conversational Assistant

A modern, full-stack AI chatbot web application with authentication, conversation persistence, and enterprise-grade security features. Powered by Groq (LLaMA 3.3) and Google Gemini APIs.

![AI Assistant](https://img.shields.io/badge/AI-Chatbot-blue) ![Python](https://img.shields.io/badge/Python-3.11+-green) ![Flask](https://img.shields.io/badge/Flask-3.1.2-red) ![License](https://img.shields.io/badge/License-MIT-yellow)

## 📚 Documentation

- **[Quick Start Guide](QUICKSTART.md)** - Get up and running in 5 minutes
- **[API Documentation](API.md)** - Complete API reference
- **[Contributing Guidelines](CONTRIBUTING.md)** - How to contribute
- **[Changelog](CHANGELOG.md)** - Version history and updates

## ✨ Features

### Core Features
- 💬 **Real-time Chat Interface** - Modern, responsive ChatGPT-style UI
- 🧠 **Multiple LLM Support** - Switch between Groq (LLaMA 3.3) and Google Gemini
- 💾 **Conversation Memory** - Context-aware responses with chat history
- 🎨 **Beautiful Dark Theme** - Sleek, modern design with smooth animations
- ⚡ **Quick Suggestions** - Pre-built prompts for common tasks
- 📱 **Mobile Responsive** - Works seamlessly on all devices
- 📄 Upload and analyze documents
- 🖼️ Upload and analyze images

### Security & Authentication
- 🔐 **User Authentication** - Secure login/register with Flask-Login
- 🗄️ **Database Integration** - SQLite with SQLAlchemy ORM
- 🛡️ **Input Validation** - XSS protection and sanitization with Bleach
- ⏱️ **Rate Limiting** - 30 requests/minute per user
- 🔒 **Password Hashing** - Werkzeug secure password storage

### User Experience
- 📝 **Conversation History** - Save and manage multiple chat sessions
- 👤 **User Profiles** - Personal account with email verification
- 🗂️ **Session Management** - Switch between saved conversations
- 🗑️ **Delete Conversations** - Remove unwanted chat history
- 📊 **Character Counter** - Real-time message length tracking

### Logging & Monitoring
- 📋 **Comprehensive Logging** - Rotating file logs for debugging
- 🔍 **Activity Tracking** - Monitor chat, auth, and error events
- 🚨 **Error Handling** - Graceful error pages and logging

## 🚀 Quick Start

### Prerequisites
- Python 3.11 or higher
- Groq API Key (free at [console.groq.com](https://console.groq.com/))
- Google Gemini API Key (optional, free at [makersuite.google.com](https://makersuite.google.com/app/apikey))

### Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/a1n2n3a4biju/ai-chatbot.git
   cd ai-chatbot
   ```

2. **Set up your API keys**
   
   Copy `.env.example` to `.env`:
   ```bash
   copy .env.example .env
   ```
   
   Edit `.env` and add your API keys:
   ```env
   ACTIVE_LLM=groq
   GROQ_API_KEY=your_groq_api_key_here
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

3. **Run the application**

   **🚀 EASIEST WAY - Double-click to run:**
   - **Windows CMD**: Double-click `run.bat`
   - **PowerShell**: Right-click `run.ps1` → "Run with PowerShell"
   
   **OR manually:**
   ```bash
   # Create virtual environment (first time only)
   python -m venv venv
   
   # Activate virtual environment
   venv\Scripts\activate    # Windows
   
   # Install dependencies
   pip install -r requirements.txt
   
   # Run the server
   set PYTHONPATH=.         # Windows CMD
   python frontend/app.py
   ```
   
   **PowerShell:**
   ```powershell
   $env:PYTHONPATH = "."
   .\venv\Scripts\python.exe frontend/app.py
   ```

4. **Open your browser**
   
   Navigate to: `http://127.0.0.1:5000`

5. **Create an account**
   - Click "Create one" to register
   - Enter username, email, and password
   - Login and start chatting!

## 🎯 Usage

### First Time Users
1. **Register** - Create an account with username, email, and password
2. **Login** - Sign in to access the chat interface

### Chatting
1. **Start chatting** - Type your message (max 4000 characters) and press Enter
2. **Use suggestions** - Click any suggestion button for quick prompts
3. **View history** - Access past conversations from the sidebar
4. **New chat** - Click "+ New Chat" to start a fresh conversation
5. **Delete chats** - Hover over conversations and click the delete icon
6. **Code formatting** - Wrap code in backticks: \`code\` or \`\`\`code block\`\`\`

### Account Management
- **Logout** - Click the logout icon in the sidebar footer
- **View profile** - See your username and email in the sidebar

## 📁 Project Structure

```
ai-chatbot/
├── ai/                      # AI logic modules
│   ├── agent.py            # AI agent orchestration
│   ├── llm.py              # LLM API integration
│   ├── memory.py           # Conversation memory
│   └── prompts.py          # System prompts
├── config/                  # Configuration
│   └── settings.py         # API keys & settings
├── data/                    # Database storage
│   └── chatbot.db          # SQLite database (auto-created)
├── frontend/                # Web application
│   ├── app.py              # Flask server with auth
│   ├── static/
│   │   ├── css/style.css   # Responsive styling
│   │   └── js/app.js       # Frontend logic
│   └── templates/
│       ├── index.html      # Main chat interface
│       ├── login.html      # Login page
│       ├── register.html   # Registration page
│       └── error.html      # Error page
├── logs/                    # Application logs
│   ├── app.log             # General app logs
│   ├── chat.log            # Chat history logs
│   ├── auth.log            # Authentication logs
│   └── error.log           # Error logs
├── models/                  # Database models
│   └── database.py         # SQLAlchemy models (User, Conversation, Message)
├── utils/                   # Utility functions
│   ├── logger.py           # Logging system
│   └── validators.py       # Input validation & sanitization
├── .env                     # Environment variables (not in git)
├── .env.example            # Environment template
├── requirements.txt        # Python dependencies
├── run.bat                 # Windows quick start
├── run.ps1                 # PowerShell quick start
├── QUICKSTART.md           # Quick setup guide
└── README.md               # This file
```

## 🛠️ Tech Stack

### Backend
- **Framework**: Flask 3.1.2
- **Authentication**: Flask-Login 0.6.3
- **Database**: Flask-SQLAlchemy 3.1.1 (SQLite)
- **Security**: Bleach 6.3.0 (XSS protection)
- **Environment**: python-dotenv 1.2.1

### Frontend
- **HTML5**: Semantic markup with Jinja2 templates
- **CSS3**: Custom responsive design with CSS Grid/Flexbox
- **JavaScript**: Vanilla ES6+ for dynamic interactions
- **UI/UX**: Dark theme, smooth animations, mobile-first

### AI Models
- **Groq API**: LLaMA 3.3-70B (Fast inference)
- **Google Gemini**: Gemini Pro (Multimodal capabilities)

### Development
- **Version Control**: Git
- **Package Manager**: pip
- **Virtual Environment**: venv
- **Logging**: Python logging with rotating file handlers

## 🔑 Getting API Keys

### Groq API (Recommended - Fast & Free)
1. Visit [console.groq.com](https://console.groq.com/)
2. Sign up for a free account
3. Navigate to "API Keys"
4. Create a new API key
5. Copy and paste into `.env` file

### Google Gemini API (Optional)
1. Visit [makersuite.google.com](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy and paste into `.env` file

## ⚙️ Configuration

Switch between AI models by editing `.env`:

```env
# Use Groq (LLaMA 3.3)
ACTIVE_LLM=groq

# Or use Gemini
ACTIVE_LLM=gemini
```

## 🐛 Troubleshooting

**Module not found error:**
```bash
# Set PYTHONPATH to project root
set PYTHONPATH=.          # Windows CMD
$env:PYTHONPATH = "."     # PowerShell
export PYTHONPATH=.       # Linux/Mac
```

**API Key errors:**
- Verify your API keys are correct in `.env`
- Check that `.env` is in the project root directory
- Ensure you've selected the correct `ACTIVE_LLM` model

**Database errors:**
- The database is auto-created in `data/chatbot.db`
- To reset: delete `data/chatbot.db` and restart the app
- Check file permissions in the `data/` directory

**Rate limit errors:**
- You can only send 30 messages per minute
- Wait a moment before sending more messages
- Clear browser cache if issue persists

**Login issues:**
- Ensure you've registered an account first
- Check username/password are correct
- Try clearing browser cookies

## 🔒 Security Features

- **Password Hashing**: Werkzeug PBKDF2 SHA256
- **XSS Protection**: HTML sanitization with Bleach
- **Rate Limiting**: IP-based request throttling
- **Input Validation**: Server-side validation for all inputs
- **Session Management**: Secure Flask sessions with secret keys
- **SQL Injection Prevention**: SQLAlchemy ORM parameterized queries

## 📊 Database Schema

### Users Table
- `id`: Primary key
- `username`: Unique username (3-20 chars)
- `email`: Unique email address
- `password_hash`: Hashed password
- `created_at`: Registration timestamp
- `last_login`: Last login timestamp

### Conversations Table
- `id`: Primary key
- `user_id`: Foreign key to Users
- `title`: Conversation title (auto-generated)
- `created_at`: Creation timestamp
- `updated_at`: Last message timestamp

### Messages Table
- `id`: Primary key
- `conversation_id`: Foreign key to Conversations
- `role`: 'user' or 'assistant'
- `content`: Message text
- `created_at`: Message timestamp

## 📝 Logging

Logs are stored in the `logs/` directory:

- **app.log**: General application events
- **chat.log**: User messages and AI responses
- **auth.log**: Login/logout/registration events
- **error.log**: Error traces and exceptions

All logs use rotating file handlers (5MB max, 5 backups).

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

**a1n2n3a4biju**
- GitHub: [@a1n2n3a4biju](https://github.com/a1n2n3a4biju)

## 🙏 Acknowledgments

- Groq for providing fast LLM inference
- Google for Gemini API access
- Flask community for excellent documentation
- All contributors and users

---

⭐ If you found this helpful, please star the repository!


