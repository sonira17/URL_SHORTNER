from datetime import datetime , timezone

from fastapi import APIRouter
from app.schemas.url import RequestShortURL, ResponseShortURL, ResponseClickCount
from app.dependencies import get_url_creation_service, get_url_redirect_service,get_url_repo
from fastapi.responses import RedirectResponse
from fastapi import HTTPException
from fastapi import Depends

router=APIRouter(
    prefix="/urls",
    tags=["URL"]
)

@router.post("/", response_model=ResponseShortURL)
async def create_url(request : RequestShortURL, url_creation_service = Depends(get_url_creation_service) ):
      url=url_creation_service.create_short_url(request.long_url, request.expires_at)
      return url 

      


@router.get('/r/{short_code}')
async def redirect_url(short_code : str,redirect_service=Depends(get_url_redirect_service) ):
      long_url= redirect_service.redirect_url(short_code)
      if long_url is None:
        raise HTTPException(
            status_code=404,
            detail="Short URL not found"
        )
      
    
      return RedirectResponse(
           url=long_url, status_code=302
      )

      
      
@router.get("/{short_code}/clicks", response_model=ResponseClickCount)
async def get_click_count(
    short_code: str,
    url_repo=Depends(get_url_repo)
):
    click_count = url_repo.get_click_count(short_code)

    if click_count is None:
        raise HTTPException(
            status_code=404,
            detail="Short URL not found"
        )

    return {
        "short_code": short_code,
        "click_count": click_count
    }


@router.get('/{short_code}/expired')
async def check_expired(short_code : str,url_repo=Depends(get_url_repo)):
    url=url_repo.get_url_by_short_code(short_code)
    if url is None:
        raise HTTPException(
            status_code=404,
            detail="Short URL not found"
        )
    if url.expires_at is None:
        return {"expired": False}
    current_time=datetime.now(timezone.utc)
    expired=url.expires_at <= current_time
    return {"expired": expired}