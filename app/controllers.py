from flask import request
from .models import User, Note
from .extensions import db
from flask_jwt_extended import (
    create_access_token,
    jwt_required,
    get_jwt_identity
)

# ================= AUTH =================

def signup():
    data = request.get_json()

    if not data or not data.get("username") or not data.get("password"):
        return {"error": "Username and password required"}, 400

    if User.query.filter_by(username=data["username"]).first():
        return {"error": "User already exists"}, 400

    user = User(username=data["username"])
    user.set_password(data["password"])

    db.session.add(user)
    db.session.commit()

    return {"message": "User created"}, 201


def login():
    data = request.get_json()

    user = User.query.filter_by(username=data.get("username")).first()

    if user and user.check_password(data.get("password")):
        token = create_access_token(identity=str(user.id))  # FIXED
        return {"access_token": token}, 200

    return {"error": "Invalid credentials"}, 401


# ================= NOTES =================

@jwt_required()
def create_note():
    user_id = int(get_jwt_identity())

    data = request.get_json()

    if not data or not data.get("title") or not data.get("content"):
        return {"error": "Title and content required"}, 400

    note = Note(
        title=data["title"],
        content=data["content"],
        user_id=user_id
    )

    db.session.add(note)
    db.session.commit()

    return {"message": "Note created"}, 201


@jwt_required()
def get_notes():
    user_id = int(get_jwt_identity())

    page = request.args.get("page", 1, type=int)
    per_page = 5

    notes = Note.query.filter_by(user_id=user_id)\
        .paginate(page=page, per_page=per_page)

    return {
        "page": page,
        "total_pages": notes.pages,
        "notes": [
            {
                "id": n.id,
                "title": n.title,
                "content": n.content
            }
            for n in notes.items
        ]
    }, 200


@jwt_required()
def update_note(id):
    user_id = int(get_jwt_identity())

    note = Note.query.filter_by(id=id, user_id=user_id).first()

    if not note:
        return {"error": "Not found"}, 404

    data = request.get_json()

    note.title = data.get("title", note.title)
    note.content = data.get("content", note.content)

    db.session.commit()

    return {"message": "Updated"}, 200


@jwt_required()
def delete_note(id):
    user_id = int(get_jwt_identity())

    note = Note.query.filter_by(id=id, user_id=user_id).first()

    if not note:
        return {"error": "Not found"}, 404

    db.session.delete(note)
    db.session.commit()

    return {"message": "Deleted"}, 200