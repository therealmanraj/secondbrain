from fastapi import APIRouter, HTTPException, status

from app.core.db import SessionDep
from app.notes import service
from app.notes.schemas import NoteCreate, NoteRead

router = APIRouter(prefix="/notes", tags=["notes"])


@router.get("", response_model=list[NoteRead])
def list_notes(db: SessionDep):
    return service.list_notes(db)


@router.post("", response_model=NoteRead, status_code=status.HTTP_201_CREATED)
def create_note(data: NoteCreate, db: SessionDep):
    return service.create_note(db, data)


@router.get("/{note_id}", response_model=NoteRead)
def get_note(note_id: int, db: SessionDep):
    note = service.get_note(db, note_id)
    if note is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Note not found")
    return note


@router.delete("/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(note_id: int, db: SessionDep):
    note = service.get_note(db, note_id)
    if note is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Note not found")
    service.delete_note(db, note)
