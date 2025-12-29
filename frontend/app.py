import os
import secrets
import sys
from datetime import datetime

from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.utils import secure_filename
import os
from flask import send_from_directory

# --------------------------------------------------
# Path setup
# --------------------------------------------------
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# --------------------------------------------------
# Local imports
# --------------------------------------------------
from ai.agent import AIAgent
from ai.analyzers import analyze_document, analyze_image
from models.database import db, User, Conversation, Message, init_db
from utils.logger import log_chat, log_auth, log_error, log_app
from utils.validators import (
    sanitize_input, validate_message, validate_username,
    validate_email, validate_password, rate_limit, get_client_ip
)

# --------------------------------------------------
# Flask app setup
# --------------------------------------------------
# --------------------------------------------------
# Flask app setup
# --------------------------------------------------
app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IS_AZURE = os.getenv("WEBSITE_INSTANCE_ID") is not None

if IS_AZURE:
    BASE_WRITE_DIR = "/home"
else:
    BASE_WRITE_DIR = BASE_DIR  # local machine

DATA_DIR = os.path.join(BASE_WRITE_DIR, "data")
UPLOAD_BASE = os.path.join(BASE_WRITE_DIR, "uploads")
DOCS_DIR = os.path.join(UPLOAD_BASE, "documents")
IMAGES_DIR = os.path.join(UPLOAD_BASE, "images")

os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(DOCS_DIR, exist_ok=True)
os.makedirs(IMAGES_DIR, exist_ok=True)

app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", secrets.token_hex(32))
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{DATA_DIR}/chatbot.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


# --------------------------------------------------
# Initialize database
# --------------------------------------------------
init_db(app)

# --------------------------------------------------
# Login manager
# --------------------------------------------------
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"
login_manager.login_message = "Please log in to access the chat."
login_manager.login_message_category = "info"

# --------------------------------------------------
# In-memory agents
# --------------------------------------------------
agents = {}


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


def get_agent(user_id):
    if user_id not in agents:
        agents[user_id] = AIAgent()
    return agents[user_id]

@app.route('/favicon.ico')
def favicon():
    return send_from_directory(
        os.path.join(app.root_path, 'static'),
        'favicon-v1.ico',
        mimetype='image/vnd.microsoft.icon'
    )

# ========================= AUTH ROUTES =========================

@app.route("/conversations", methods=["GET"])
@login_required
def get_conversations():
    conversations = (
        Conversation.query
        .filter_by(user_id=current_user.id)
        .order_by(Conversation.updated_at.desc())
        .limit(20)
        .all()
    )

    return jsonify([
        {
            "id": c.id,
            "title": c.title,
            "updated_at": c.updated_at.isoformat()
        }
        for c in conversations
    ])

@app.route("/conversation/<int:conversation_id>", methods=["GET"])
@login_required
def get_conversation(conversation_id):
    conversation = Conversation.query.filter_by(
        id=conversation_id,
        user_id=current_user.id
    ).first()

    if not conversation:
        return jsonify({"error": "Conversation not found"}), 404

    return jsonify({
        "id": conversation.id,
        "title": conversation.title,
        "messages": [
            {
                "role": m.role,
                "content": m.content
            }
            for m in conversation.messages
        ]
    })
@app.route("/conversation/<int:conversation_id>", methods=["DELETE"])
@login_required
def delete_conversation(conversation_id):
    conversation = Conversation.query.filter_by(
        id=conversation_id,
        user_id=current_user.id
    ).first()

    if not conversation:
        return jsonify({"error": "Conversation not found"}), 404

    db.session.delete(conversation)
    db.session.commit()

    return jsonify({"status": "success"})


@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("index"))

    if request.method == "POST":
        username = sanitize_input(request.form.get("username", ""))
        password = request.form.get("password", "")

        user = User.query.filter_by(username=username).first()

        if user and user.check_password(password):
            login_user(user, remember=True)
            user.last_login = datetime.utcnow()
            db.session.commit()

            log_auth("LOGIN", username, True, get_client_ip())
            return redirect(request.args.get("next") or url_for("index"))

        flash("Invalid username or password", "error")

    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("index"))

    if request.method == "POST":
        username = sanitize_input(request.form.get("username", ""))
        email = sanitize_input(request.form.get("email", ""))
        password = request.form.get("password", "")
        confirm = request.form.get("confirm_password", "")

        errors = []

        valid, e = validate_username(username)
        if not valid: errors.extend(e)

        valid, e = validate_email(email)
        if not valid: errors.extend(e)

        valid, e = validate_password(password)
        if not valid: errors.extend(e)

        if password != confirm:
            errors.append("Passwords do not match")

        if User.query.filter_by(username=username).first():
            errors.append("Username already exists")

        if User.query.filter_by(email=email).first():
            errors.append("Email already registered")

        if errors:
            for err in errors:
                flash(err, "error")
            return render_template("register.html")

        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        log_auth("REGISTER", username, True, get_client_ip())
        flash("Registration successful. Please log in.", "success")
        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/logout")
@login_required
def logout():
    agents.pop(current_user.id, None)
    logout_user()
    flash("Logged out successfully", "info")
    return redirect(url_for("login"))

# ========================= MAIN ROUTES =========================

@app.route("/")
@login_required
def index():
    conversations = (
        Conversation.query
        .filter_by(user_id=current_user.id)
        .order_by(Conversation.updated_at.desc())
        .limit(20)
        .all()
    )
    return render_template("index.html", conversations=conversations)


@app.route("/chat", methods=["POST"])
@login_required
@rate_limit(max_requests=30, window_seconds=60)
def chat():
    try:
        data = request.get_json()
        message = sanitize_input(data.get("message", ""))
        conversation_id = data.get("conversation_id")

        valid, errors = validate_message(message)
        if not valid:
            return jsonify({"error": errors[0]}), 400

        conversation = None
        if conversation_id:
            conversation = Conversation.query.get(conversation_id)
            if not conversation or conversation.user_id != current_user.id:
                conversation = None

        if not conversation:
            conversation = Conversation(
                user_id=current_user.id,
                title=message[:50]
            )
            db.session.add(conversation)
            db.session.commit()

        db.session.add(Message(
            conversation_id=conversation.id,
            role="user",
            content=message
        ))

        agent = get_agent(current_user.id)
        reply = agent.run(message)

        db.session.add(Message(
            conversation_id=conversation.id,
            role="assistant",
            content=reply
        ))

        conversation.updated_at = datetime.utcnow()
        db.session.commit()

        return jsonify({
            "reply": reply,
            "conversation_id": conversation.id
        })

    except Exception as e:
        log_error("CHAT_ERROR", str(e), current_user.id)
        return jsonify({"error": "Something went wrong"}), 500

# ========================= FILE ANALYZER =========================

@app.route("/analyze", methods=["POST"])
@login_required
def analyze():
    try:
        if "file" not in request.files:
            return jsonify({"error": "No file uploaded"}), 400

        file = request.files["file"]
        query = request.form.get("query", "").strip()

        if not file.filename:
            return jsonify({"error": "Empty filename"}), 400

        filename = secure_filename(file.filename)
        ext = os.path.splitext(filename)[1].lower()

        if ext in [".pdf", ".docx", ".txt"]:
            path = os.path.join(DOCS_DIR, filename)
            file.save(path)
            result = analyze_document(path, query)

        elif ext in [".png", ".jpg", ".jpeg", ".webp"]:
            path = os.path.join(IMAGES_DIR, filename)
            file.save(path)
            result = analyze_image(path, query)

        else:
            return jsonify({"error": "Unsupported file type"}), 400

        return jsonify({"reply": result})

    except Exception as e:
        log_error("ANALYZE_ERROR", str(e), current_user.id)
        return jsonify({"error": "File analysis failed"}), 500

# ========================= MISC =========================

@app.route("/clear", methods=["POST"])
@login_required
def clear_chat():
    agents[current_user.id] = AIAgent()
    return jsonify({"status": "success"})


@app.errorhandler(404)
def not_found(e):
    return render_template("error.html", error="Page not found"), 404


@app.errorhandler(500)
def server_error(e):
    return render_template("error.html", error="Server error"), 500


# ========================= RUN =========================

if __name__ == "__main__":
    log_app("Application started")
    app.run()
