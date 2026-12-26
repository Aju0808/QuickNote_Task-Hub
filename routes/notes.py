from flask import Blueprint, render_template, request, redirect, url_for

notes_bp = Blueprint("notes", __name__)

notes = []

# View saved notes
@notes_bp.route("/notes")
def view_notes():
    return render_template("notes.html", notes=notes)


# Create a new note
@notes_bp.route("/notes/add", methods=["POST"])
def add_note():
    title = request.form.get("title", "").strip()
    body = request.form.get("body", "").strip()

    if title and body:
        notes.append({
            "title": title,
            "body": body
        })

    return redirect(url_for("notes.view_notes"))


# Delete a note
@notes_bp.route("/notes/delete/<int:note_id>", methods=["POST"])
def delete_note(note_id):
    if 0 <= note_id < len(notes):
        notes.pop(note_id)

    return redirect(url_for("notes.view_notes"))