import json
from pathlib import Path
from infrastructure.storage import Storage
from domain.transaction import Transaction

class JsonStorage(Storage):
    def __init__(self,filename):
        self.filename = filename
        
    
    def save(self,transactions):
        with open(self.filename, 'w') as file:
            json.dump([data.to_dict() for data in transactions], file, indent=4)
            
    
    def load(self):
        
        if not Path(self.filename).exists():
            return []
        
        with open(self.filename, 'r') as file:
            data = json.load(file)
        
        return [Transaction.from_dict(item) for item in data]          