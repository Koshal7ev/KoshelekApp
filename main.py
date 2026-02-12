from core.models import Account
from services.banking_service import BankService

def main():
    print("=== МОБИЛЬНЫЙ БАНКИНГ 'KOSHELEK' ===")
    
    # Создаем тестового пользователя
    user_account = Account(owner="Алексей", balance=15000.0, account_number="1234-5678")
    service = BankService(user_account)
    
    print(f"Пользователь: {user_account.owner}")
    print(service.get_balance_info())
    
    # Кредитный блок
    loan_sum = 100000.0
    loan_term = 12
    interest = 22.5
    
    print(f"\nЗаявка на кредит: {loan_sum} KGS на {loan_term} месяцев")
    
    decision = service.check_credit_eligibility(loan_sum)
    print(f"Решение банка: {decision.value}")
    
    if decision.value == "Одобрен":
        monthly = service.calculate_monthly_payment(loan_sum, interest, loan_term)
        print(f"Ваш ежемесячный платеж: {monthly} KGS")

if __name__ == "__main__":
    main()