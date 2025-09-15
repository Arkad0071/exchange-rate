"""
ИСПРАВЛЕННЫЙ калькулятор арбитража с правильной логикой
"""
from typing import List, Dict, Tuple
from ..models.data_models import *


class FixedArbitrageCalculator:
    """Исправленный калькулятор арбитражных маршрутов"""
    
    def __init__(self, settings: CalculationSettings):
        self.settings = settings
        self.rates = settings.exchange_rates
        self.commissions = settings.commissions
        
        print(f"Инициализация калькулятора:")
        print(f"  Начальная валюта: {settings.start_currency}")
        print(f"  Начальная сумма: {settings.start_amount}")
        print(f"  Доступно курсов: {len(self.rates)}")
    
    def calculate_routes(self) -> List[ArbitrageRoute]:
        """Рассчитывает все возможные арбитражные маршруты"""
        routes = []
        
        start_currency = self.settings.start_currency
        start_amount = self.settings.start_amount
        
        print(f"\nНачинаем расчет маршрутов для {start_amount} {start_currency.value}")
        
        if start_currency == Currency.RUB:
            # Маршрут 1: RUB → USD → AMD (через Bybit)
            route1 = self._calculate_rub_usd_amd_bybit(start_amount)
            if route1:
                routes.append(route1)
                
            # Маршрут 2: RUB → AMD (прямо через обменник)
            route2 = self._calculate_rub_amd_direct(start_amount)
            if route2:
                routes.append(route2)
                
        elif start_currency == Currency.AMD:
            # Маршрут 1: AMD → USD → RUB (через Bybit)
            route1 = self._calculate_amd_usd_rub_bybit(start_amount)
            if route1:
                routes.append(route1)
                
            # Маршрут 2: AMD → RUB (прямо через обменник)
            route2 = self._calculate_amd_rub_direct(start_amount)
            if route2:
                routes.append(route2)
        
        # Сортируем по прибыли (лучшие сначала)
        routes.sort(key=lambda x: x.profit_loss_percent, reverse=True)
        
        print(f"\nИтого найдено маршрутов: {len(routes)}")
        for i, route in enumerate(routes):
            print(f"  {i+1}. {route.start_currency.value} → {route.final_currency.value}: {route.profit_loss_percent:+.2f}%")
        
        return routes
    
    def _calculate_rub_usd_amd_bybit(self, start_amount: float) -> ArbitrageRoute:
        """RUB → USD → AMD через Bybit P2P"""
        try:
            print(f"\n🔄 Расчет: RUB → USD → AMD (Bybit)")
            print(f"   Начальная сумма: {start_amount} RUB")
            
            # Шаг 1: RUB → USD
            # Ищем курс USD/RUB для покупки долларов
            usd_rub_rate = self._find_rate(Currency.USD, Currency.RUB, ExchangeType.BYBIT_P2P)
            if not usd_rub_rate:
                print("   ❌ Не найден курс USD/RUB")
                return None
                
            # Покупаем USD за RUB - используем курс покупки USD (сколько RUB нужно за 1 USD)
            usd_buy_price = usd_rub_rate.buy_rate  # 95.0 RUB за 1 USD
            
            # Применяем комиссию Bybit (0.1%)
            commission1 = start_amount * 0.001
            amount_after_comm1 = start_amount - commission1
            usd_amount = amount_after_comm1 / usd_buy_price  # Делим на цену USD
            
            print(f"   Покупка USD: 1 USD = {usd_buy_price} RUB")
            print(f"   Комиссия: {commission1} RUB")
            print(f"   Получили: {usd_amount:.4f} USD")
            
            # Шаг 2: USD → AMD
            usd_amd_rate = self._find_rate(Currency.USD, Currency.AMD, ExchangeType.BYBIT_P2P)
            if not usd_amd_rate:
                print("   ❌ Не найден курс USD/AMD")
                return None
                
            # Продаем USD за AMD - используем курс продажи USD
            amd_sell_price = usd_amd_rate.sell_rate  # 390.0 AMD за 1 USD
            
            # Применяем комиссию Bybit (0.1%)
            commission2 = usd_amount * 0.001
            amount_after_comm2 = usd_amount - commission2
            final_amd = amount_after_comm2 * amd_sell_price
            
            print(f"   Продажа USD: 1 USD = {amd_sell_price} AMD")
            print(f"   Комиссия: {commission2:.4f} USD")
            print(f"   Итого: {final_amd:.2f} AMD")
            
            # Рассчитываем прибыль в рублевом эквиваленте
            # Переводим итоговую сумму обратно в рубли для сравнения
            equivalent_rub = (final_amd / amd_sell_price) * usd_buy_price
            profit_loss = equivalent_rub - start_amount
            profit_percent = (profit_loss / start_amount) * 100
            
            print(f"   Эквивалент в RUB: {equivalent_rub:.2f}")
            print(f"   Прибыль/убыток: {profit_loss:.2f} RUB ({profit_percent:.2f}%)")
            
            return ArbitrageRoute(
                steps=[],
                start_currency=Currency.RUB,
                start_amount=start_amount,
                final_currency=Currency.AMD,
                final_amount=final_amd,
                profit_loss=profit_loss,
                profit_loss_percent=profit_percent,
                total_commission=commission1 + (commission2 * usd_buy_price)
            )
            
        except Exception as e:
            print(f"   ❌ Ошибка: {e}")
            return None
    
    def _calculate_rub_amd_direct(self, start_amount: float) -> ArbitrageRoute:
        """RUB → AMD прямо через обменник"""
        try:
            print(f"\n🔄 Расчет: RUB → AMD (прямо)")
            print(f"   Начальная сумма: {start_amount} RUB")
            
            # Ищем курс RUB/AMD
            rub_amd_rate = self._find_rate(Currency.RUB, Currency.AMD, ExchangeType.EXCHANGER)
            if not rub_amd_rate:
                print("   ❌ Не найден курс RUB/AMD")
                return None
                
            exchange_rate = rub_amd_rate.sell_rate  # 4.0 AMD за 1 RUB
            
            # Применяем комиссию обменника (1%)
            commission = start_amount * 0.01
            amount_after_comm = start_amount - commission
            final_amd = amount_after_comm * exchange_rate
            
            print(f"   Курс: 1 RUB = {exchange_rate} AMD")
            print(f"   Комиссия: {commission} RUB")
            print(f"   Итого: {final_amd:.2f} AMD")
            
            # Прибыль в рублевом эквиваленте
            equivalent_rub = final_amd / exchange_rate
            profit_loss = equivalent_rub - start_amount
            profit_percent = (profit_loss / start_amount) * 100
            
            print(f"   Эквивалент в RUB: {equivalent_rub:.2f}")
            print(f"   Прибыль/убыток: {profit_loss:.2f} RUB ({profit_percent:.2f}%)")
            
            return ArbitrageRoute(
                steps=[],
                start_currency=Currency.RUB,
                start_amount=start_amount,
                final_currency=Currency.AMD,
                final_amount=final_amd,
                profit_loss=profit_loss,
                profit_loss_percent=profit_percent,
                total_commission=commission
            )
            
        except Exception as e:
            print(f"   ❌ Ошибка: {e}")
            return None
    
    def _calculate_amd_usd_rub_bybit(self, start_amount: float) -> ArbitrageRoute:
        """AMD → USD → RUB через Bybit P2P"""
        try:
            print(f"\n🔄 Расчет: AMD → USD → RUB (Bybit)")
            print(f"   Начальная сумма: {start_amount} AMD")
            
            # Шаг 1: AMD → USD
            usd_amd_rate = self._find_rate(Currency.USD, Currency.AMD, ExchangeType.BYBIT_P2P)
            if not usd_amd_rate:
                print("   ❌ Не найден курс USD/AMD")
                return None
                
            # Продаем AMD за USD - используем курс покупки USD (сколько AMD нужно за 1 USD)
            usd_buy_price_amd = usd_amd_rate.buy_rate  # 380.0 AMD за 1 USD
            
            # Применяем комиссию
            commission1 = start_amount * 0.001
            amount_after_comm1 = start_amount - commission1
            usd_amount = amount_after_comm1 / usd_buy_price_amd
            
            print(f"   Продажа AMD: 1 USD = {usd_buy_price_amd} AMD")
            print(f"   Комиссия: {commission1} AMD")
            print(f"   Получили: {usd_amount:.4f} USD")
            
            # Шаг 2: USD → RUB
            usd_rub_rate = self._find_rate(Currency.USD, Currency.RUB, ExchangeType.BYBIT_P2P)
            if not usd_rub_rate:
                print("   ❌ Не найден курс USD/RUB")
                return None
                
            # Продаем USD за RUB - используем курс продажи USD
            rub_sell_price = usd_rub_rate.sell_rate  # 96.0 RUB за 1 USD
            
            # Применяем комиссию
            commission2 = usd_amount * 0.001
            amount_after_comm2 = usd_amount - commission2
            final_rub = amount_after_comm2 * rub_sell_price
            
            print(f"   Продажа USD: 1 USD = {rub_sell_price} RUB")
            print(f"   Комиссия: {commission2:.4f} USD")
            print(f"   Итого: {final_rub:.2f} RUB")
            
            # Прибыль
            profit_loss = final_rub - start_amount
            profit_percent = (profit_loss / start_amount) * 100
            
            print(f"   Прибыль/убыток: {profit_loss:.2f} ({profit_percent:.2f}%)")
            
            return ArbitrageRoute(
                steps=[],
                start_currency=Currency.AMD,
                start_amount=start_amount,
                final_currency=Currency.RUB,
                final_amount=final_rub,
                profit_loss=profit_loss,
                profit_loss_percent=profit_percent,
                total_commission=commission1 + (commission2 * usd_buy_price_amd)
            )
            
        except Exception as e:
            print(f"   ❌ Ошибка: {e}")
            return None
    
    def _calculate_amd_rub_direct(self, start_amount: float) -> ArbitrageRoute:
        """AMD → RUB прямо через обменник"""
        try:
            print(f"\n🔄 Расчет: AMD → RUB (прямо)")
            print(f"   Начальная сумма: {start_amount} AMD")
            
            # Ищем обратный курс RUB/AMD
            rub_amd_rate = self._find_rate(Currency.RUB, Currency.AMD, ExchangeType.EXCHANGER)
            if not rub_amd_rate:
                print("   ❌ Не найден курс RUB/AMD")
                return None
                
            # Обратный курс: AMD → RUB
            amd_to_rub_rate = 1.0 / rub_amd_rate.sell_rate  # 1/4.0 = 0.25 RUB за 1 AMD
            
            # Применяем комиссию
            commission = start_amount * 0.01
            amount_after_comm = start_amount - commission
            final_rub = amount_after_comm * amd_to_rub_rate
            
            print(f"   Курс: 1 AMD = {amd_to_rub_rate:.4f} RUB")
            print(f"   Комиссия: {commission} AMD")
            print(f"   Итого: {final_rub:.2f} RUB")
            
            # Прибыль
            profit_loss = final_rub - start_amount
            profit_percent = (profit_loss / start_amount) * 100
            
            print(f"   Прибыль/убыток: {profit_loss:.2f} ({profit_percent:.2f}%)")
            
            return ArbitrageRoute(
                steps=[],
                start_currency=Currency.AMD,
                start_amount=start_amount,
                final_currency=Currency.RUB,
                final_amount=final_rub,
                profit_loss=profit_loss,
                profit_loss_percent=profit_percent,
                total_commission=commission
            )
            
        except Exception as e:
            print(f"   ❌ Ошибка: {e}")
            return None
    
    def _find_rate(self, from_currency: Currency, to_currency: Currency, platform: ExchangeType) -> ExchangeRate:
        """Находит курс обмена"""
        for rate in self.rates.values():
            if (rate.from_currency == from_currency and 
                rate.to_currency == to_currency and 
                rate.platform == platform):
                return rate
        return None
