from dataclasses import dataclass
from datetime import datetime
import uuid

@dataclass
class Transaction:
    sender: str
    receiver: str
    amount: float
    transaction_id: str =  uuid.uuid4().hex[:10].upper()
    timestamp: datetime = datetime.now()
    
    
    def to_dict(self):
        return {
            'sender': self.sender,
            'receiver': self.receiver,
            'amount': self.amount,
            'transaction_id': self.transaction_id,
            'timestamp': self.timestamp.isoformat()
        }
    
    @classmethod
    def from_dict(cls,data):
        return cls(
            sender=data['sender'],
            receiver=data['receiver'],
            amount=data['amount'],
            transaction_id=data['transaction_id'],
            timestamp=datetime.fromisoformat(data['timestamp']),
        )    
        
