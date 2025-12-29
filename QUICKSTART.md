# 🚀 Quick Start Guide - AI Chatbot

## Super Easy Method (Recommended)

### Step 1: Setup API Key
1. Get your FREE Groq API key from: https://console.groq.com/
2. Open `.env` file and paste your API key

### Step 2: Run the App
**Just double-click** `run.bat` (or `run.ps1` for PowerShell)

### Step 3: Register & Chat!
1. Open your browser at: http://127.0.0.1:5000
2. Click "Create one" to register a new account
3. Login and start chatting!

---

## 🔐 New Features

### User Authentication
- **Register**: Create an account with username, email, and password
- **Login**: Secure login with password hashing
- **Logout**: End your session safely

### Conversation History
- Your chats are saved automatically
- Switch between past conversations
- Delete conversations you no longer need

### Security Features
- Rate limiting (30 requests/minute)
- Input validation & sanitization
- XSS protection with Bleach

---

## Manual Method

```powershell
# 1. Create virtual environment (first time only)
python -m venv venv

# 2. Install packages
.\venv\Scripts\pip install -r requirements.txt

# 3. Run the server
$env:PYTHONPATH = "."
.\venv\Scripts\python.exe frontend/app.py
```

---

## 🔧 Troubleshooting

**"Module not found" error?**
- Make sure you set PYTHONPATH: `$env:PYTHONPATH = "."`

**"API key" error?**
- Check your `.env` file has the correct API key
- Make sure ACTIVE_LLM is set to "groq"

**Port already in use?**
- Stop any other Flask apps running on port 5000
- Or change the port in `frontend/app.py`

**Database error?**
- The database is created automatically in `data/chatbot.db`
- Delete this file to reset all data

---

## 📝 What You Need

- ✅ Python 3.11 or higher
- ✅ Groq API Key (free)
- ✅ Internet connection

That's it! Enjoy your AI chatbot! 🎉
