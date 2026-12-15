"""Business logic for notes. No HTTP here, so it can be reused and tested directly."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.notes.models import Note
from app.notes.schemas import NoteCreate


def list_notes(db: Session) -> list[Note]:
    return list(db.scalars(select(Note).order_by(Note.created_at.desc())))


def get_note(db: Session, note_id: int) -> Note | None:
    return db.get(Note, note_id)


def create_note(db: Session, data: NoteCreate) -> Note:
    note = Note(**data.model_dump())
    db.add(note)
    db.commit()
    db.refresh(note)
    return note


def delete_note(db: Session, note: Note) -> None:
    db.delete(note)
    db.commit()
