"""
Отладка калькулятора арбитража
"""
import sys
import os
sys.path.append(os.path.dirname(__file__))

from src.models.data_models import *
from src.calculations.arbitrage_calculator import ArbitrageCalculator

def debug_calculator():
    """Отладка работы калькулятора"""
    
    print("=== ОТЛАДКА КАЛЬКУЛЯТОРА ===")
    
    # Тестовые курсы
    exchange_rates = {
        "USD_RUB_BYBIT": ExchangeRate(Currency.USD, Currency.RUB, 95.0, 96.0, ExchangeType.BYBIT_P2P),
        "USD_AMD_BYBIT": ExchangeRate(Currency.USD, Currency.AMD, 380.0, 390.0, ExchangeType.BYBIT_P2P),
        "RUB_AMD_EXCHANGER": ExchangeRate(Currency.RUB, Currency.AMD, 4.0, 4.1, ExchangeType.EXCHANGER),
    }
    
    print("\n1. Курсы обмена:")
    for key, rate in exchange_rates.items():
        print(f"   {key}: {rate.from_currency.value} → {rate.to_currency.value}")
        print(f"   Покупка: {rate.buy_rate}, Продажа: {rate.sell_rate}")
    
    # Комиссии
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
    
    print(f"\n2. Начальные параметры:")
    print(f"   Валюта: {settings.start_currency.value}")
    print(f"   Сумма: {settings.start_amount}")
    
    # Создаем калькулятор
    calc = ArbitrageCalculator(settings)
    
    print(f"\n3. Калькулятор создан, курсов в нем: {len(calc.exchange_rates)}")
    for key, rate in calc.exchange_rates.items():
        print(f"   {key}: {rate.from_currency.value}→{rate.to_currency.value} = {rate.sell_rate}")
    
    # Тестируем простой маршрут
    print(f"\n4. Тестируем простой маршрут RUB → AMD через обменник:")
    
    # Прямой расчет
    start_amount = 10000
    print(f"   Начальная сумма: {start_amount} RUB")
    
    # Ищем курс RUB → AMD
    rate_found = None
    for rate in exchange_rates.values():
        if rate.from_currency == Currency.RUB and rate.to_currency == Currency.AMD:
            rate_found = rate
            break
    
    if rate_found:
        print(f"   Найден курс: {rate_found.sell_rate} AMD за 1 RUB")
        result_amount = start_amount * rate_found.sell_rate
        print(f"   Без комиссии получится: {result_amount} AMD")
        
        # С комиссией 1%
        commission = start_amount * 0.01
        amount_after_commission = start_amount - commission
        final_amount = amount_after_commission * rate_found.sell_rate
        print(f"   С комиссией 1%: {final_amount} AMD")
        print(f"   Прибыль/убыток: {final_amount - start_amount}")
    else:
        print("   ❌ Курс RUB → AMD не найден!")
    
    # Тестируем калькулятор
    print(f"\n5. Тестируем калькулятор:")
    try:
        routes = calc.calculate_all_routes()
        print(f"   Найдено маршрутов: {len(routes)}")
        
        for i, route in enumerate(routes[:3]):
            print(f"   Маршрут {i+1}:")
            print(f"     Начало: {route.start_amount} {route.start_currency.value}")
            print(f"     Конец: {route.final_amount:.2f} {route.final_currency.value}")
            print(f"     Прибыль: {route.profit_loss:.2f} ({route.profit_loss_percent:.2f}%)")
            print(f"     Шагов: {len(route.steps)}")
            
    except Exception as e:
        print(f"   ❌ Ошибка в калькуляторе: {e}")

if __name__ == "__main__":
    debug_calculator()
