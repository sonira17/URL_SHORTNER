# publish the click event through producer 

import uuid 
import redis 

class ClickTrackService:
    def __init__(self,click_event_producer):
        self.click_event_producer=click_event_producer

    def track_event(self,short_code):
        event={
            "event_id": str(uuid.uuid4()),
            "event_name":"url_clicked",
            "short_code":short_code
        }
        try:
            self.click_event_producer.publish_event(event)
            return True
        except redis.RedisError as e:
            print(f"Error publishing event: {e}")
            return False




