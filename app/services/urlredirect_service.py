# first we have to fetch the short code in redis 
# if the short code is not present in redis then we have to fetch it from postgres 
# if it is present in postgres then - set it into the redis and redirect the user 

from datetime import datetime , timezone
import redis 

class URLRedirectService:
    # dependency injection 
    def __init__(self, url_repo, cache,click_track_service):
        self.url_repo=url_repo
        self.cache=cache
        self.click_track_service=click_track_service

    def redirect_url(self,short_code):
        # fetch if short code is present inside the cache 
        try:
            long_url=self.cache.get(short_code)
            
        except redis.RedisError as e:
            print(f"Error occurred while fetching from cache: {e}")
            long_url=None

        if long_url is not None:
            # cache hit
            self.click_track_service.track_event(short_code) 
            return long_url

        # Cache miss 
        # fetch the short code from database
        url=self.url_repo.get_url_by_short_code(short_code)
        if url is None:
            return None
        long_url=url.long_url
        if url.expires_at is not None:
            current_time=datetime.now(timezone.utc)
            if url.expires_at <= current_time:
                return None

            ttl=int(
                (url.expires_at - current_time).total_seconds()
            )

        else:
            ttl=3600

        if ttl > 0:
            try:
                self.cache.set(short_code,long_url, ttl)
            except redis.RedisError as e:
                print(f"Error occurred while setting cache: {e}")
        self.click_track_service.track_event(short_code)

        return long_url
    

        