# click event worker consume the event and process that event means increase the click count into the database 
import json
import time
import uuid 
from redis.exceptions import WatchError 

class ClickEventWorker:
    def __init__(self, url_repo, redis_client):
        self.url_repo=url_repo
        self.redis_client=redis_client
        

    def consume_event(self):
        

        # move an event from the msg queue to processing queue 
        item=self.redis_client.brpoplpush("click_events", "processing_events", timeout=5)
        worker_token=str(uuid.uuid4())
        
        if item is None:
            return

        try:
            event=json.loads(item)
            short_code=event["short_code"]
            event_id=event["event_id"]
            pipe=self.redis_client.pipeline()
            pipe.multi()

            expiration_timestamp=time.time()+30
            
            pipe.zadd("processing_leases",{
                    event_id: expiration_timestamp
                })
            pipe.hset("processing_owners", event_id,worker_token)
            
            pipe.execute()
            self.url_repo.process_click_count(short_code,event_id)
            self.ack(item,event_id,worker_token)
        except Exception:
            raise


    def ack(self,item,event_id, worker_token):
        pipe=self.redis_client.pipeline()
        try:
            pipe.watch("processing_owners", "processing_leases","event_attempts","processing_events")
            # checking the current owner of the token
            current_owner= pipe.hget("processing_owners", event_id)
            lease_score = pipe.zscore(
            "processing_leases", event_id
        )
            if lease_score is None or lease_score <= time.time():
                return False

            if current_owner!=worker_token:
                return False
            pipe.multi()
            # remove the successfully processed event 
            pipe.lrem("processing_events",1,item)
            # remove the lease of the event from the processing_leases
            pipe.zrem("processing_leases",event_id)
            pipe.hdel("event_attempts", event_id)
            pipe.hdel("processing_owners", event_id)
            pipe.execute()
            return True
        except WatchError:
            print(f"Could not ack event: {event_id}")
            return False
        finally:
            pipe.reset()



    def recover_expired_event(self):
        
        current_timestamp=time.time()
        # if processing fails then the event is peresnt in processing lease if it is not expired so we have to find out those event and 
        # push into the processing_events
        # for this zrangebyscore 
        # this will return the event which is exprired
        expired_events=self.redis_client.zrangebyscore(
            "processing_leases", "-inf", current_timestamp
        )
        # fetch the events from the processing_events and push the expoired events into the click event queue 
        # fetch event from processing events
        events=self.redis_client.lrange("processing_events", 0 , -1)

        # events is a list of json string 
        for raw_event in events:
            event=json.loads(raw_event)
            event_id=event["event_id"]
            
            if event_id in expired_events:
                # self.redis_client.lpush("click_events",event)
                # self.redis_client.lrem("processing_events", 1, event)
                # self.redis_client.zrem("processing_leases", event_id)
                for attempt in range(3):
                    # for atomic transactions 
                    pipe=self.redis_client.pipeline()
                    try:

                        # find the current attempt 
                        
               
                        # this watch will providde concurrency control 
                        pipe.watch("processing_events", "processing_leases", "processing_owners","event_attempts")

                        # fetch the latest events
                        lease_score=pipe.zscore("processing_leases", event_id)
                        # check the lease is still exist or expired
                        if lease_score is None or lease_score > time.time():
                            
                            break
                        # latest event from the processing_events
                        latest_events=pipe.lrange("processing_events", 0 , -1)
                        raw_event=None
                        for item in latest_events:
                            if json.loads(item)["event_id"] == event_id:
                                raw_event = item
                                break
                        if raw_event is None:
                           
                            break
                        # find out the current attempt for processing the event 
                        current_attempt=pipe.hget("event_attempts",event_id)

                        current_attempt = int(current_attempt or 0)
                        current_attempt += 1
                        pipe.multi()
                        pipe.hset("event_attempts",event_id,current_attempt)
                            
                        if current_attempt >=3 :
                                print(f"{event} is pushed into the dlq")
                                pipe.lpush("event_dlq", raw_event)
                                pipe.lrem("processing_events", 1 , raw_event)
                                pipe.hdel("processing_owners",event_id)
                                pipe.zrem("processing_leases", event_id)
                                pipe.execute()
                                break
                        else:

                    # start transaction 
                                
                                pipe.lpush("click_events", raw_event)

                                pipe.lrem("processing_events", 1, raw_event)

                                pipe.zrem("processing_leases", event_id)
                                pipe.hdel("processing_owners", event_id)

                                pipe.execute()
                                break

                    except WatchError:
                        if attempt == 2:
                            print(f"Could not recover event: {event_id}")
                    finally:
                        pipe.reset()

    def run(self):
        while True:
            self.recover_expired_event()
            self.consume_event()
                        


    






