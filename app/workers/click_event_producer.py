# receive a click event 
# publish that event to the message queue 
# the worker will consume it later 
# example event is produced 

# {
#     "event_id": "unique-event-id",
#     "event_name": "url_clicked",
#     "short_code": "abc123"
# }

# initailly redis has a empty queue - click_events=[] --> empty
import json 

class ClickEventProducer:
    def __init__(self, redis_client):
        self.redis_client=redis_client


    def publish_event(self,event):
        # the type of event is json but redis does not store it json so we serialize them into string 
        event_data=json.dumps(event)
        # it will push the data into the left side of the redis list 
        # click_events = [
#     '{"event_name": "url_clicked", "short_code": "abc123"}'
# ]
        self.redis_client.lpush("click_events",event_data)
        



