from abc import ABC, abstractmethod

class AccountRepository(ABC):

    @abstractmethod
    def get(self, owner):
        pass

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def save(self, account):
        pass
    


class InMemoryAccountRepository(
    AccountRepository
):

    def __init__(self):
        self._accounts = {}

    def get(self, owner):
        return self._accounts.get(owner)

    def get_all(self):
        return list(
            self._accounts.values()
        )

    def save(self, account):
        self._accounts[
            account.name
        ] = account