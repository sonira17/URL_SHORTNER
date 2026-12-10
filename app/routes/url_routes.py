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
async def redirect_url(short_code : str,redirect_service=Depends(get_url_redirect_service), url_repo=Depends(get_url_repo) ):
      long_url= redirect_service.redirect_url(short_code)
      if long_url is None:
        raise HTTPException(
            status_code=404,
            detail="Short URL not found"
        )
      url_repo.process_click_count(short_code, event_id=short_code)
    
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