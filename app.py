from flask import Flask, jsonify, request, render_template
from dotenv import load_dotenv
from datetime import datetime
import os

from models import Note
from commands import CreateNoteCommand
from observers import NoteSubject, LoggerObserver

load_dotenv()

app = Flask(__name__, static_folder='static', template_folder='templates')


class NoteStore:
    def __init__(self):
        self.notes = []
        self._serial = 1

    def next_serial(self):
        s = self._serial
        self._serial += 1
        return s

    def add_note(self, title, content, pinned=False):
        note = Note(
            id=len(self.notes) + 1,
            title=title,
            content=content,
            serial_number=self.next_serial(),
            date=datetime.utcnow().isoformat() + 'Z',
            pinned=pinned,
        )
        self.notes.append(note)
        return note


note_store = NoteStore()
subject = NoteSubject()
subject.register(LoggerObserver())


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/notes', methods=['GET'])
def list_notes():
    return jsonify([n.to_dict() for n in note_store.notes])


@app.route('/api/notes', methods=['POST'])
def create_note():
    data = request.get_json() or {}
    title = data.get('title', '').strip()
    content = data.get('content', '').strip()
    if not title:
        return jsonify({'error': 'title is required'}), 400

    # Use Command pattern to execute creation
    cmd = CreateNoteCommand(note_store, subject, title=title, content=content)
    note = cmd.execute()
    return jsonify(note.to_dict()), 201


if __name__ == '__main__':
    app.run(debug=True, port=int(os.environ.get('PORT', 5000)))
