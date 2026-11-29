from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import uvicorn

from api.routes import router
from core.db import init_db

app = FastAPI(title="Support AI Bot Admin")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

app.mount("/", StaticFiles(directory="admin", html=True), name="admin")

if __name__ == "__main__":
    init_db()
    uvicorn.run("api.main:app", host="127.0.0.1", port=8000, reload=True)