from domain.account import Account
from services.mpesa_service import MpesaService
from infrastructure.json_storage import JsonStorage
from domain.history import TransactionHistory
from domain.notification import Notification





storage = JsonStorage('transactions.json')
transactions = storage.load()
history = TransactionHistory(transactions)
notifier = Notification()

alice = Account('Alice', 500)
bob = Account('Bob', 20)
amount = 100

accounts ={
    'Alice': alice,
    'Bob': bob
}

storage.load()
service = MpesaService(
    history=history,
    storage=storage,
    notifier=notifier,
)

service.transfer(
    sender=alice,
    receiver=bob,
    amount=amount,
)

# print(sender.balance)
# print(receiver.balance)

