import httpx
from typing import List, Dict, Any, Optional
from utils.config import get_settings

class GitHubService:
    def __init__(self, pat: str):
        self.pat = pat
        self.base_url = get_settings().github_api_base_url
        self.headers = {
            "Authorization": f"Bearer {self.pat}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        }

    async def get_user_repositories(self) -> List[Dict[str, Any]]:
        """Fetch all repositories for the authenticated user."""
        async with httpx.AsyncClient(headers=self.headers, base_url=self.base_url) as client:
            response = await client.get("/user/repos")
            response.raise_for_status()
            return response.json()

    async def create_repository(self, name: str, description: Optional[str] = None, private: bool = False) -> Dict[str, Any]:
        """Create a new repository for the authenticated user."""
        async with httpx.AsyncClient(headers=self.headers, base_url=self.base_url) as client:
            payload = {
                "name": name,
                "description": description,
                "private": private
            }
            response = await client.post("/user/repos", json=payload)
            response.raise_for_status()
            return response.json()

def get_github_service() -> GitHubService:
    settings = get_settings()
    return GitHubService(pat=settings.github_pat)
