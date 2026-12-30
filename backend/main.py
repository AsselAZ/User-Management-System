# this import is used to avoid circular imports 
# importing FastAPI to create the app instance
from fastapi import FastAPI, HTTPException, Depends
from schemas import UserCreate, UserUpdateAddress, UserUpdate
from database import  get_db
from models import User as UserModel
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from routers import users

app = FastAPI()
app.include_router(users.router)

@app.get("/")
async def root():
    return {"welcome": "to my first user managment"}