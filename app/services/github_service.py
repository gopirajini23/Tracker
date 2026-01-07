import httpx
from app.core.config import settings

async def fetch_repo(owner: str, name: str):
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{settings.GITHUB_API_BASE}/repos/{owner}/{name}")
        r.raise_for_status()
        return r.json()
