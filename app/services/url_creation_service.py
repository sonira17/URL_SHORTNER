from app.models.url import URL
from typing import Optional
from datetime import datetime

class URLCreationService:
    def __init__(self, short_code_generator, url_repo):
        self.short_code_generator=short_code_generator
        self.url_repo=url_repo

    def create_short_url(self,long_url,expires_at : Optional[datetime]=None):
        while True:
            short_code=self.short_code_generator.generate_short_code()
            # check wheather the short code already exists
            existing_url=self.url_repo.get_url_by_short_code(short_code)
            if existing_url is None:
                break

        url=URL(
                short_code=short_code,
                long_url=long_url,
                expires_at=expires_at
            )

        saved_url=self.url_repo.insert(url)
        return saved_url






