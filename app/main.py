from fastapi import FastAPI
from app.api.routes import router
from app.db.base import Base
from app.db.session import engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="GitHub Repo Tracker")
app.include_router(router)
