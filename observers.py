class NoteSubject:
    def __init__(self):
        self._observers = []

    def register(self, observer):
        if observer not in self._observers:
            self._observers.append(observer)

    def unregister(self, observer):
        if observer in self._observers:
            self._observers.remove(observer)

    def notify(self, note, event='updated'):
        for obs in list(self._observers):
            try:
                obs.update(note, event)
            except Exception:
                # Keep notifying others even if one fails
                pass


class LoggerObserver:
    def update(self, note, event):
        print(f"[LoggerObserver] Note {event}: id={note.id}, title='{note.title}', serial={note.serial_number}")
