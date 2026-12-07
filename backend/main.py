# this import is used to avoid circular imports 
from typing import Optional
# importing FastAPI to create the app instance
from fastapi import FastAPI

app = FastAPI()

@app.get("/")

def read_root():
    return {"Welcome ": " to my first real project"}



