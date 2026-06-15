import json
from infrastructure.storage import Storage

class FakeStorage(Storage):
    def __init__(self):
        self.saved_data = []
    
    def save(self,transactions):
        self.saved_data = transactions
        
    def load(self):
        return self.saved_data    