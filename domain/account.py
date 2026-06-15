class Account:
    
    def __init__(self,name: str,balance: float = 0):
        if balance < 0 :
            raise ValueError(
                'Balance cannot be negative'
            )
        self.name = name
        self.balance = balance
         
    def deposit(self,amount: float):
        if amount <= 0:
            raise ValueError('Inavalid amount')
        self.balance += amount
    
    def withdraw(self,amount: float):
        if amount <= 0:
            raise ValueError('Inavalid amount')
        if amount > self.balance:
            raise Exception(
                'Insufficient funds'
            )
        
        self.balance -= amount       
            
             
    def to_dict(self):
        return {
            'name': self.name,
            'balance': self.balance
        }       
            
        
        
  
             