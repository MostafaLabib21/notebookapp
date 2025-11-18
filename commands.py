class Command:
    def execute(self):
        raise NotImplementedError()


class CreateNoteCommand(Command):
    def __init__(self, store, subject, title, content, pinned=False):
        self.store = store
        self.subject = subject
        self.title = title
        self.content = content
        self.pinned = pinned

    def execute(self):
        note = self.store.add_note(self.title, self.content, pinned=self.pinned)
        # Notify observers about the created note
        try:
            self.subject.notify(note, event='created')
        except Exception:
            # Observers should not break command execution
            pass
        return note
