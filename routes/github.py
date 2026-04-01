from fastapi import APIRouter, Depends, HTTPException, status
from typing import List, Optional
from pydantic import BaseModel
from services.github_service import GitHubService, get_github_service
import httpx

router = APIRouter(prefix="/repos", tags=["github"])

class RepoCreate(BaseModel):
    name: str
    description: Optional[str] = None
    private: bool = False

@router.get("/")
async def list_repositories(service: GitHubService = Depends(get_github_service)):
    """Fetch authenticated user's repositories."""
    try:
        repos = await service.get_user_repositories()
        return repos
    except httpx.HTTPStatusError as e:
        raise HTTPException(
            status_code=e.response.status_code, 
            detail=f"GitHub API Error: {e.response.text}"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail=str(e)
        )

@router.post("/")
async def create_repository(repo: RepoCreate, service: GitHubService = Depends(get_github_service)):
    """Create a new repository."""
    try:
        new_repo = await service.create_repository(
            name=repo.name, 
            description=repo.description, 
            private=repo.private
        )
        return new_repo
    except httpx.HTTPStatusError as e:
        raise HTTPException(
            status_code=e.response.status_code, 
            detail=f"GitHub API Error: {e.response.text}"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail=str(e)
        )
