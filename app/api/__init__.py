from flask import Blueprint, jsonify, request
from flask_login import login_required, current_user
from ..models import Note
from .. import db

api_bp = Blueprint('api', __name__)

#Маршруты защищены авторизацией

@api_bp.route('/notes', methods=['GET'])
@login_required
def get_notes():
    notes = Note.query.filter_by(user_id=current_user.id).all()
    return jsonify([{
        'id': n.id,
        'title': n.title,
        'content': n.content
    } for n in notes])

@api_bp.route('/notes', methods=['POST'])
@login_required
def create_note():
    data = request.get_json()
    if not data or 'title' not in data or 'content' not in data:
        return jsonify({'error': 'Title and content required'}), 400

    note = Note(
        title=data['title'],
        content=data['content'],
        user_id=current_user.id
    )
    db.session.add(note)
    db.session.commit()
    return jsonify({'id': note.id}), 201

@api_bp.route('/notes/<int:id>', methods=['PUT'])
@login_required
def update_note(id):
    note = Note.query.get_or_404(id)
    if note.user_id != current_user.id and not current_user.is_admin:
        return jsonify({'error': 'Access denied'}), 403

    data = request.get_json()
    note.title = data.get('title', note.title)
    note.content = data.get('content', note.content)
    db.session.commit()
    return jsonify({'id': note.id})

@api_bp.route('/notes/<int:id>', methods=['DELETE'])
@login_required
def delete_note(id):
    note = Note.query.get_or_404(id)
    if note.user_id != current_user.id and not current_user.is_admin:
        return jsonify({'error': 'Access denied'}), 403

    db.session.delete(note)
    db.session.commit()
    return '', 204