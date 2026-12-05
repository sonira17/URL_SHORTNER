from abc import ABC, abstractmethod

class ConnectCache(ABC):
    @abstractmethod 
    def connect(self):
        pass

    @abstractmethod
    def disconnect(self):
        pass

    @abstractmethod
    def get(self,short_code):
        pass

    @abstractmethod
    def set(self,short_code, long_url, ttl):
        pass

    @abstractmethod
    def delete(self,short_code):
        pass

    
    
