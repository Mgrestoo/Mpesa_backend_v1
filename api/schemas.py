from pydantic import BaseModel

class TransferResponse(BaseModel):
    success: bool
    message: str
    transaction_id: str