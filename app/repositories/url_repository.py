

# insert the url 
# find the url by short code
# delete url using short code 
# find the click count by short code 

from app.models.url import URL
from app.models.events import Events
from sqlalchemy import select , update
from sqlalchemy.dialects.postgresql import insert
from datetime import datetime,timezone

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

    def process_click_count(self,short_code,event_id):
        try:
            with self.session.begin():
                # insert the event into the events table if it is not there
                stmt=(insert(Events).values(event_id=event_id).on_conflict_do_nothing(index_elements=["event_id"]).returning(Events.event_id))
                result=self.session.execute(stmt)
                # give me single item returned by this query or return none if nothing is found 
                # scalar: Extracts the first column of the row rather than returning a tuple
                inserted_event=result.scalar_one_or_none()

                # if event already exists skip processing
                if inserted_event is None:
                    return False

                # else increment the click count in postgres as well
                stmt2 = (update(URL).where(URL.short_code == short_code).values(click_count=URL.click_count + 1))

                result = self.session.execute(stmt2)

                if result.rowcount == 0:
                    raise ValueError("URL not found")

            return True
        # true means - event processed successfully , false means - event is already processesd 

        except Exception:
            raise

    def is_expired(self, short_code):
        stmt=select(URL).where(URL.short_code==short_code)
        url_res=self.session.scalars(stmt).one_or_none()
        if url_res is None:
            return None
        if url_res.expires_at is None:
           return False

        current_time = datetime.now(timezone.utc)
        if current_time < url_res.expires_at:
            return False
        else: 
            return True
        
    
        

         
         
        




