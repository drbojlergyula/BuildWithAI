"""Customer and staff accounts, kept in memory."""
from dataclasses import dataclass


@dataclass
class Account:
    id: int
    name: str
    email: str
    is_staff: bool = False


@dataclass
class Session:
    account_id: int
    is_staff: bool = False


class AccountStore:
    def __init__(self):
        self._accounts = {}
        self._next_id = 1

    def create(self, name: str, email: str, is_staff: bool = False) -> Account:
        account = Account(id=self._next_id, name=name, email=email, is_staff=is_staff)
        self._accounts[account.id] = account
        self._next_id += 1
        return account

    def get(self, account_id: int):
        return self._accounts.get(account_id)

    def all(self) -> list:
        return list(self._accounts.values())
