from __future__ import annotations

from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from .. import db
from ..models import Todo


todo_bp = Blueprint("todo", __name__, url_prefix="/todos")


@todo_bp.route("/")
@login_required
def list_todos():
    todos = (
        Todo.query.filter_by(user_id=current_user.id)
        .order_by(Todo.created_at.desc())
        .all()
    )
    return render_template("todo/list.html", todos=todos)


@todo_bp.route("/create", methods=["GET", "POST"])
@login_required
def create_todo():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()

        if not title:
            flash("Judul tidak boleh kosong.", "danger")
        else:
            todo = Todo(
                title=title,
                description=description or None,
                user_id=current_user.id,
            )
            db.session.add(todo)
            db.session.commit()
            flash("Todo berhasil ditambahkan.", "success")
            return redirect(url_for("todo.list_todos"))

    return render_template("todo/create.html")


@todo_bp.route("/<int:todo_id>/edit", methods=["GET", "POST"])
@login_required
def edit_todo(todo_id: int):
    todo = Todo.query.filter_by(id=todo_id, user_id=current_user.id).first_or_404()

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        completed = request.form.get("completed") == "on"

        if not title:
            flash("Judul tidak boleh kosong.", "danger")
        else:
            todo.title = title
            todo.description = description or None
            todo.completed = completed
            db.session.commit()
            flash("Todo berhasil diperbarui.", "success")
            return redirect(url_for("todo.list_todos"))

    return render_template("todo/edit.html", todo=todo)


@todo_bp.route("/<int:todo_id>/delete", methods=["POST"])
@login_required
def delete_todo(todo_id: int):
    todo = Todo.query.filter_by(id=todo_id, user_id=current_user.id).first_or_404()
    db.session.delete(todo)
    db.session.commit()
    flash("Todo berhasil dihapus.", "info")
    return redirect(url_for("todo.list_todos"))
