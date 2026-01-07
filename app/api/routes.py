from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.schemas.repository import RepoCreate, RepoUpdate, RepoResponse
from app.services.github_service import fetch_repo
from app.services.repository_service import *

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/repositories", response_model=RepoResponse, status_code=201)
async def create_repository(payload: RepoCreate, db: Session = Depends(get_db)):
    data = await fetch_repo(payload.owner, payload.name)
    repo_data = {
        "name": payload.name,
        "owner": payload.owner,
        "stars": data["stargazers_count"],
        "url": data["html_url"]
    }
    return create_repo(db, repo_data)

@router.get("/repositories/{repo_id}", response_model=RepoResponse)
def read_repository(repo_id: int, db: Session = Depends(get_db)):
    repo = get_repo(db, repo_id)
    if not repo:
        raise HTTPException(status_code=404)
    return repo

@router.put("/repositories/{repo_id}", response_model=RepoResponse)
def update_repository(repo_id: int, payload: RepoUpdate, db: Session = Depends(get_db)):
    repo = get_repo(db, repo_id)
    if not repo:
        raise HTTPException(status_code=404)
    return update_repo(db, repo, payload.stars)

@router.delete("/repositories/{repo_id}", status_code=204)
def delete_repository(repo_id: int, db: Session = Depends(get_db)):
    repo = get_repo(db, repo_id)
    if not repo:
        raise HTTPException(status_code=404)
    delete_repo(db, repo)
