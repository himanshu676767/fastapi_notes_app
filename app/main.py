from fastapi import FastAPI
from . import models, databases
from .routes import auth_routes, note_routes

models.Base.metadata.create_all(bind=databases.engine)

app = FastAPI(title="FastAPI Notes App")

app.include_router(auth_routes.router)
app.include_router(note_routes.router)
