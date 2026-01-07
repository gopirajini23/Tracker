from sqlalchemy.orm import Session
from app.models.repository import Repository

def create_repo(db: Session, data):
    repo = Repository(**data)
    db.add(repo)
    db.commit()
    db.refresh(repo)
    return repo

def get_repo(db: Session, repo_id: int):
    return db.query(Repository).filter(Repository.id == repo_id).first()

def update_repo(db: Session, repo, stars: int):
    repo.stars = stars
    db.commit()
    db.refresh(repo)
    return repo

def delete_repo(db: Session, repo):
    db.delete(repo)
    db.commit()
