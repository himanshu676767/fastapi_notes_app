from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import schemas, models, databases, auth

router = APIRouter(prefix="/notes", tags=["Notes"])

@router.post("/", response_model=schemas.NoteOut)
def create_note(note: schemas.NoteCreate, db: Session = Depends(databases.get_db), user: models.User = Depends(auth.get_current_user)):
	new_note = models.Note(title=note.title, content=note.content, owner_id=user.id)
	db.add(new_note)
	db.commit()
	db.refresh(new_note)
	return new_note

@router.get("/", response_model=List[schemas.NoteOut])
def get_notes(db: Session = Depends(databases.get_db), user: models.User = Depends(auth.get_current_user)):
	return db.query(models.Note).filter(models.Note.owner_id == user.id).all()

@router.get("/{note_id}", response_model=schemas.NoteOut)
def get_note(note_id: int, db: Session = Depends(databases.get_db), user: models.User = Depends(auth.get_current_user)):
	note = db.query(models.Note).filter(models.Note.id == note_id, models.Note.owner_id == user.id).first()
	if not note:
		raise HTTPException(status_code=404, detail="Note not found")
	return note
