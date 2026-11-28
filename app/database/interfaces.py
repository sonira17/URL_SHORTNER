from abc import ABC , abstractmethod 


class ConnectDB(ABC):
    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def disconnect(self):
        pass
