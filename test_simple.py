"""
Простой тест арбитражного калькулятора
"""
import sys
import os
sys.path.append(os.path.dirname(__file__))

from src.models.data_models import *
from src.calculations.arbitrage_calculator import ArbitrageCalculator

def test_simple_arbitrage():
    """Простой тест расчета арбитража"""
    
    # Создаем тестовые курсы
    exchange_rates = {
        "USD_RUB_BYBIT": ExchangeRate(Currency.USD, Currency.RUB, 95.0, 96.0, ExchangeType.BYBIT_P2P),
        "USD_AMD_BYBIT": ExchangeRate(Currency.USD, Currency.AMD, 385.0, 387.0, ExchangeType.BYBIT_P2P),
        "RUB_AMD_EXCHANGER": ExchangeRate(Currency.RUB, Currency.AMD, 4.0, 4.0, ExchangeType.EXCHANGER),
    }
    
    # Создаем тестовые комиссии
    commissions = {
        "USD_RUB_BYBIT_P2P": Commission(ExchangeType.BYBIT_P2P, Currency.USD, Currency.RUB, 0.1),
        "RUB_AMD_EXCHANGER": Commission(ExchangeType.EXCHANGER, Currency.RUB, Currency.AMD, 1.0),
    }
    
    # Настройки
    settings = CalculationSettings(
        exchange_rates=exchange_rates,
        commissions=commissions,
        balance=Balance(100000, 50000),
        start_currency=Currency.RUB,
        start_amount=10000
    )
    
    # Создаем и тестируем калькулятор
    calc = ArbitrageCalculator(settings)
    
    # Тестируем простой обмен RUB → AMD
    route = calc._calculate_route((ExchangeType.RU_CARD, ExchangeType.EXCHANGER))
    
    if route:
        print("✅ Тест пройден!")
        print(f"Маршрут: RUB → AMD")
        print(f"Начальная сумма: {route.start_amount} {route.start_currency.value}")
        print(f"Итоговая сумма: {route.final_amount:.2f} {route.final_currency.value}")
        print(f"Прибыль/убыток: {route.profit_loss:.2f}")
        print(f"Прибыль %: {route.profit_loss_percent:.2f}%")
    else:
        print("❌ Тест не пройден - маршрут не рассчитан")

if __name__ == "__main__":
    test_simple_arbitrage()
