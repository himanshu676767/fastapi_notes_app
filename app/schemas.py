from pydantic import BaseModel
from typing import Optional, List

# User
class UserCreate(BaseModel):
	username: str
	password: str

class UserOut(BaseModel):
	id: int
	username: str

	class Config:
		orm_mode = True

# Note
class NoteBase(BaseModel):
	title: str
	content: str

class NoteCreate(NoteBase):
	pass

class NoteOut(NoteBase):
	id: int
	owner_id: int

	class Config:
		orm_mode = True
