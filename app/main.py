from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field

from app.checker import check_essay
from app.config import APP_NAME

app = FastAPI(title=APP_NAME, version="1.0.0")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


class WritingRequest(BaseModel):
    question: str = Field(..., min_length=10)
    essay: str = Field(..., min_length=50)


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/health")
def health_check():
    return {"status": "ok", "message": "IELTS Writing Checker API is running"}


@app.post("/api/check")
def check_writing(data: WritingRequest):
    result = check_essay(data.question, data.essay)
    return result
