from domain.account import Account
from services.mpesa_service import MpesaService
from infrastructure.json_storage import JsonStorage
from domain.history import TransactionHistory
from domain.notification import Notification
from infrastructure.InMemoryAccountRepository import InMemoryAccountRepository





storage = JsonStorage('transactions.json')
transactions = storage.load()
history = TransactionHistory(transactions)
notifier = Notification()
repository = InMemoryAccountRepository()

alice = Account('Restoo', 500)
bob = Account('James', 20)

repository.save(alice)
repository.save(bob)
# print(accounts['Alice'])
# print(accounts.get('Bob'))

storage.load()
service = MpesaService(
    repository=repository,
    history=history,
    storage=storage,
    notifier=notifier,
)

service.transfer(
    sender=alice,
    receiver=bob,
    amount=10,
)

# print(sender.balance)
# print(receiver.balance)

