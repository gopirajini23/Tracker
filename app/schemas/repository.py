from pydantic import BaseModel

class RepoCreate(BaseModel):
    owner: str
    name: str

class RepoUpdate(BaseModel):
    stars: int

class RepoResponse(BaseModel):
    id: int
    owner: str
    name: str
    stars: int
    url: str

    class Config:
        orm_mode = True
