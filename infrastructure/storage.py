from abc import ABC, abstractmethod

class Storage(ABC):
    
    @abstractmethod
    def save(self,transactions):
        pass
    
    @abstractmethod
    def load(self) -> list:
        pass