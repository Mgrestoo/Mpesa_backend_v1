
class TransactionHistory:
    def __init__(self, transactions):
        self._transactions = (transactions or [])
        
    
    def add_transaction(self,transaction):
        self._transactions.append(transaction)
        
    def get_transactions(self):
        return self._transactions.copy()         