from core.models import CreditStatus, Account

class BankService:
    def __init__(self, account: Account):
        self.account = account

    def get_balance_info(self):
        return f"Счет: {self.account.account_number} | Баланс: {self.account.balance} KGS"

    def calculate_monthly_payment(self, amount: float, rate: float, term: int):
        # Формула аннуитетного платежа
        monthly_rate = rate / 12 / 100
        payment = amount * (monthly_rate / (1 - (1 + monthly_rate) ** -term))
        return round(payment, 2)

    def check_credit_eligibility(self, amount: float):
        # Логика: одобряем, если запрашиваемая сумма не больше баланса x10
        if amount <= self.account.balance * 10:
            return CreditStatus.APPROVED
        return CreditStatus.REJECTED