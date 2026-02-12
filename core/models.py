from dataclasses import dataclass
from enum import Enum

class CreditStatus(Enum):
    PENDING = "На рассмотрении"
    APPROVED = "Одобрен"
    REJECTED = "Отклонен"

@dataclass
class Account:
    owner: str
    balance: float
    account_number: str

@dataclass
class Credit:
    amount: float
    term_months: int
    interest_rate: float
    status: CreditStatus = CreditStatus.PENDING