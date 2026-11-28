

# insert the url 
# find the url by short code
# delete url using short code 
# find the click count by short code 

from app.models.url import URL
from sqlalchemy import select , update

class URLRepository:
    def __init__(self,session):
        self.session=session

    def insert(self,url : URL):
        self.session.add(url)
        try:
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise
        self.session.refresh(url)
        return url 

    def get_url_by_short_code(self,short_code):
        stmt=select(URL).where(URL.short_code==short_code)
        url_res=self.session.scalars(stmt).one_or_none()
        if url_res is None:
            return None
        else:
            return url_res

    def delete(self, short_code):
        stmt=select(URL).where(URL.short_code==short_code)
        url_res=self.session.scalars(stmt).one_or_none()
        if url_res is None:
            return None
        self.session.delete(url_res)
        try:
            self.session.commit()
        except:
            self.session.rollback()
            raise
        return url_res

    def get_click_count(self,short_code):
        stmt=select(URL).where(URL.short_code==short_code)
        url_res=self.session.scalars(stmt).one_or_none()
        if url_res is None:
            return None
        return url_res.click_count

    def increment_click_count(self,short_code):
        # this will perfom the atomic operation 
        stmt = ( update(URL).where(URL.short_code == short_code).values(click_count=URL.click_count + 1).returning(URL.click_count))
        new_count = self.session.scalar(stmt)
        
        if new_count is None:
            return None
            
        self.session.commit()
        return new_count


