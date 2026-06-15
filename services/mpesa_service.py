import uuid
from datetime import datetime
from domain.transaction import Transaction
from domain.transferresult import TransferResult
from domain.exception import InvalidTransferError, AccountNotFoundError


class MpesaService:
    def __init__(self,history,storage,notifier, repository):
        self.history = history
        self.storage = storage
        self.notifier = notifier
        self.repository = repository
            
        
    
    def transfer(self,sender,receiver,amount):
        if amount <= 0:
            raise ValueError(
                'Amount must be positive'
            )        
        if sender == receiver:
            raise InvalidTransferError('Cannot send to yourself')
        
        sender.withdraw(amount)
        receiver.deposit(amount)
        
        transaction = Transaction(
            sender=sender.name,
            receiver=receiver.name,
            amount=amount,
            transaction_id= uuid.uuid4().hex[:10],
            timestamp=datetime.utcnow()
            
        )    
        self.history.add_transaction(
            transaction
        )
        
        self.storage.save(
            self.history.get_transactions()
        )
        self.notifier.send(
            f"KES {amount} sent to {receiver.name}"
        )
        
        
        return TransferResult(
            success=True,
            message="Transfer successful",
            transaction=transaction
        )
        
        
    def get_transactions(self):
        return self.history.get_transactions()
    
    def get_account(self,owner):
        
        account = self.repository.get(owner)
        
        if account is None:
            raise AccountNotFoundError(
                f"Account '{owner}' not found"
            )
        
        return account    
            
    def get_all_accounts(self):
        return self.repository.get_all()        