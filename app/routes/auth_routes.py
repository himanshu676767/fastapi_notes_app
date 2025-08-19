from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from .. import schemas, models, databases, auth

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register")
def register(user: schemas.UserCreate, db: Session = Depends(databases.get_db)):
	db_user = db.query(models.User).filter(models.User.username == user.username).first()
	if db_user:
		raise HTTPException(status_code=400, detail="Username already registered")
	hashed_pw = auth.get_password_hash(user.password)
	new_user = models.User(username=user.username, password=hashed_pw)
	db.add(new_user)
	db.commit()
	db.refresh(new_user)
	return {"msg": "User created successfully"}

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(databases.get_db)):
	user = db.query(models.User).filter(models.User.username == form_data.username).first()
	if not user or not auth.verify_password(form_data.password, user.password):
		raise HTTPException(status_code=400, detail="Invalid Credentials")
	token = auth.create_access_token(data={"sub": user.username})
	return {"access_token": token, "token_type": "bearer"}
