from dataclasses import dataclass
from .transaction import Transaction

@dataclass
class TransferResult:
    success: bool
    message: str
    transaction: Transaction | None = None