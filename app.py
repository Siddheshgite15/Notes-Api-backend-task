from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from datetime import datetime
import re

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///notes.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)
limiter = Limiter(get_remote_address, app=app)

# ------------------ Database Model ------------------

class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "content": self.content,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat()
        }

with app.app_context():
    db.create_all()

# ------------------ Helpers ------------------

def clean(text):
    return re.sub(r"\s+", " ", text.strip())

# ------------------ 1. CREATE NOTE ------------------

@app.route("/notes", methods=["POST"])
@limiter.limit("5 per minute")
def create_note():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Invalid JSON"}), 400

    title = clean(data.get("title", ""))
    content = clean(data.get("content", ""))

    if not title or not content:
        return jsonify({"error": "Title and content are required"}), 400

    note = Note(title=title, content=content)
    db.session.add(note)
    db.session.commit()

    return jsonify(note.to_dict()), 201

# ------------------ 2. GET ALL NOTES ------------------

@app.route("/notes", methods=["GET"])
def get_notes():
    notes = Note.query.order_by(Note.updated_at.desc()).all()
    return jsonify([n.to_dict() for n in notes])

# ------------------ 3. UPDATE NOTE ------------------

@app.route("/notes/<int:id>", methods=["PUT"])
def update_note(id):
    note = Note.query.get(id)
    if not note:
        return jsonify({"error": "Note not found"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid JSON"}), 400

    changed = False

    if "title" in data:
        new_title = clean(data["title"])
        if new_title and new_title != note.title:
            note.title = new_title
            changed = True

    if "content" in data:
        new_content = clean(data["content"])
        if new_content and new_content != note.content:
            note.content = new_content
            changed = True

    if not changed:
        return jsonify({"message": "No changes detected"}), 200

    note.updated_at = datetime.utcnow()
    db.session.commit()

    return jsonify(note.to_dict())

# ------------------ 4. SEARCH NOTES ------------------

@app.route("/notes/search", methods=["GET"])
def search_notes():
    q = clean(request.args.get("q", ""))

    if not q:
        return jsonify({"error": "Search query cannot be empty"}), 400

    q = q.lower()

    notes = Note.query.all()
    result = []

    for note in notes:
        if q in note.title.lower() or q in note.content.lower():
            result.append(note.to_dict())

    return jsonify(result)

# ------------------

if __name__ == "__main__":
    app.run(debug=True)
