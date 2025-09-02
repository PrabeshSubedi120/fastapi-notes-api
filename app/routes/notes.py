# app/routes/notes.py
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from .. import schemas, crud, auth
from ..database import get_db

router = APIRouter()

def note_to_response(note):
    return {
        "id": note.id,
        "title": note.title,
        "content": note.content,
        "tags": crud.tags_str_to_list(note.tags),
        "is_favorite": note.is_favorite,
        "is_pinned": note.is_pinned,
        "reminder": note.reminder,
        "owner_id": note.owner_id,
        "created_at": note.created_at,
        "updated_at": note.updated_at
    }

@router.post("/", response_model=schemas.NoteOut)
def create_note(note_in: schemas.NoteCreate, db: Session = Depends(get_db), current_user = Depends(auth.get_current_user)):
    note = crud.create_note(db, owner_id=current_user.id, note_in=note_in)
    return note_to_response(note)

@router.get("/", response_model=List[schemas.NoteOut])
def list_notes(
    skip: int = 0, limit: int = 20,
    search: Optional[str] = Query(None),
    tags: Optional[str] = Query(None, description="comma separated tags"),
    db: Session = Depends(get_db),
    current_user = Depends(auth.get_current_user)
):
    tag_list = [t.strip() for t in tags.split(",")] if tags else None
    notes = crud.get_notes(db, owner_id=current_user.id, skip=skip, limit=limit, search=search, tags=tag_list)
    return [note_to_response(n) for n in notes]

@router.get("/{note_id}", response_model=schemas.NoteOut)
def get_note(note_id: int, db: Session = Depends(get_db), current_user = Depends(auth.get_current_user)):
    note = crud.get_note(db, note_id=note_id, owner_id=current_user.id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note_to_response(note)

@router.put("/{note_id}", response_model=schemas.NoteOut)
def update_note(note_id: int, note_in: schemas.NoteUpdate, db: Session = Depends(get_db), current_user = Depends(auth.get_current_user)):
    note = crud.get_note(db, note_id=note_id, owner_id=current_user.id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    updated = crud.update_note(db, note, note_in)
    return note_to_response(updated)

@router.delete("/{note_id}")
def delete_note(note_id: int, db: Session = Depends(get_db), current_user = Depends(auth.get_current_user)):
    note = crud.get_note(db, note_id=note_id, owner_id=current_user.id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    crud.delete_note(db, note)
    return {"detail": "Note deleted"}
