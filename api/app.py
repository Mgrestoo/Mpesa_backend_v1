from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import HTTPException
from .bootstrap import service
from domain.exception import AccountNotFoundError

app = FastAPI()

class AccountResponse(BaseModel):
    owner: str
    balance: float
    
class TransactionResponse(BaseModel):
    transaction_id: str
    sender: str
    receiver: str
    amount : float

class TransferRequest(BaseModel):
    sender: str
    receiver: str
    amount: float
    
class TransferResponse(BaseModel):
    success: bool
    message: str
    transaction_id: str   
    
class BalanceResponse(BaseModel):
    owner: str
    balance: float     
    

@app.post("/transfer",response_model=TransferResponse)
def transfer(request: TransferRequest):
    sender = service.repository.get(request.sender)
    receiver = service.repository.get(request.receiver)
    
    if sender is None:
        raise HTTPException(
            status_code=404,
            detail="Sender account not found"
        )
    
    if receiver is None:
        raise HTTPException(
            status=404,
            detail='Receiver account not found'
        )    
    
    result = service.transfer(
    sender=sender,
    receiver=receiver,
    amount=request.amount,
)
    
    return TransferResponse(
        success=result.success,
        message=result.message,
        transaction_id=result.transaction.transaction_id
    )

@app.get('/transactions', response_model=list[TransactionResponse])
def get_transaction():
    transactions = service.get_transactions()
    return [
        TransactionResponse(
            transaction_id=t.transaction_id,
            sender=t.sender,
            receiver=t.receiver,
            amount=t.amount
        )
        for t in transactions
    ]
    
@app.get("/balance/{owner}", response_model=BalanceResponse)
def get_balance(owner: str):
    
    try:
        account = service.get_account(owner)
    
    except AccountNotFoundError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )
    
    return BalanceResponse(
        owner=account.name,
        balance=account.balance
    )   
    
@app.get(
    "/accounts",
    response_model=list[AccountResponse]
)
def get_accounts():

    accounts = service.get_all_accounts()

    return [
        AccountResponse(
            owner=account.name,
            balance=account.balance
        )
        for account in accounts
    ]     