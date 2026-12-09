from fastapi import APIRouter
from app.schemas.url import RequestShortURL, ResponseShortURL, ResponseClickCount
from app.dependencies import get_url_creation_service
from fastapi import Depends

router=APIRouter(
    prefix="/urls",
    tags=["URL"]
)

@router.post("/", response_model=ResponseShortURL)
async def create_url(request : RequestShortURL, url_creation_service = Depends(get_url_creation_service) ):
      url=url_creation_service.create_short_url(request.long_url, request.expires_at)
      return url 

      


    
