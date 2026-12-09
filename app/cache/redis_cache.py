import redis 
from app.cache.interfaces import ConnectCache

class ConnectRedis(ConnectCache):
    def __init__(self):
        self.connection=redis.Redis(host='localhost', port=6379, decode_responses=True)

    def connect(self):
        self.connection.ping()
        return self.connection

    def disconnect(self):
        self.connection.close()

    def get(self,short_code):
        return self.connection.get(short_code)

    def set(self,short_code, long_url, ttl):
        self.connection.set(short_code, long_url, ex=ttl)

    def delete(self,short_code):
        self.connection.delete(short_code)
