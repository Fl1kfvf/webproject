from flask import Blueprint, render_template, request, redirect, url_for, flash, abort
from flask_login import login_required, current_user
from ..models import Note
from .. import db

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    if current_user.is_authenticated:
        notes = Note.query.filter_by(user_id=current_user.id).all()
        return render_template('index.html', notes=notes)
    return render_template('index.html')

@main_bp.route('/note/new', methods=['GET', 'POST'])
@login_required
def new_note():
    if request.method == 'POST':
        note = Note(
            title=request.form['title'],
            content=request.form['content'],
            user_id=current_user.id
        )
        db.session.add(note)
        db.session.commit()
        return redirect(url_for('main.index'))
    return render_template('note_form.html', title='Новая заметка')

@main_bp.route('/note/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit_note(id):
    note = Note.query.get_or_404(id)
    if note.author != current_user and not current_user.is_admin:
        abort(403)
    if request.method == 'POST':
        note.title = request.form['title']
        note.content = request.form['content']
        db.session.commit()
        return redirect(url_for('main.index'))
    return render_template('note_form.html', note=note, title='Редактировать')

@main_bp.route('/note/<int:id>/delete')
@login_required
def delete_note(id):
    note = Note.query.get_or_404(id)
    if note.author != current_user and not current_user.is_admin:
        abort(403)
    db.session.delete(note)
    db.session.commit()
    return redirect(url_for('main.index'))