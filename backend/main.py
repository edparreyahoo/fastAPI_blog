from fastapi import FastAPI
from core.config import settings

app = FastAPI(tittle=settings.PROJECT_TITLE,version=settings.PROJECT_VERSION)

@app.get("/")
def hello():
    return {"msg":"Hello FASTAPI"}

