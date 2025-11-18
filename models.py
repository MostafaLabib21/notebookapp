from dataclasses import dataclass


@dataclass
class Note:
    id: int
    title: str
    content: str
    serial_number: int
    date: str
    pinned: bool = False

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'serial_number': self.serial_number,
            'date': self.date,
            'pinned': self.pinned,
        }
