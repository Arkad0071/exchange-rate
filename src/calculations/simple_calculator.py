"""
Упрощенный калькулятор арбитража
"""
from typing import List, Dict, Tuple
from ..models.data_models import *


class SimpleArbitrageCalculator:
    """Упрощенный калькулятор арбитражных маршрутов"""
    
    def __init__(self, settings: CalculationSettings):
        self.settings = settings
        self.rates = settings.exchange_rates
        self.commissions = settings.commissions
        
    def calculate_routes(self) -> List[ArbitrageRoute]:
        """Рассчитывает простые арбитражные маршруты"""
        routes = []
        
        start_currency = self.settings.start_currency
        start_amount = self.settings.start_amount
        
        print(f"Начинаем расчет: {start_amount} {start_currency.value}")
        print(f"Доступно курсов: {len(self.rates)}")
        
        # Простые маршруты
        if start_currency == Currency.RUB:
            # RUB → USD → AMD
            route1 = self._calculate_rub_usd_amd(start_amount)
            if route1:
                routes.append(route1)
                
            # RUB → AMD (прямо)
            route2 = self._calculate_rub_amd_direct(start_amount)
            if route2:
                routes.append(route2)
                
        elif start_currency == Currency.AMD:
            # AMD → USD → RUB
            route1 = self._calculate_amd_usd_rub(start_amount)
            if route1:
                routes.append(route1)
                
            # AMD → RUB (прямо)
            route2 = self._calculate_amd_rub_direct(start_amount)
            if route2:
                routes.append(route2)
        
        # Сортируем по прибыли
        routes.sort(key=lambda x: x.profit_loss_percent, reverse=True)
        
        print(f"Найдено маршрутов: {len(routes)}")
        for r in routes:
            print(f"  {r.start_currency.value} → {r.final_currency.value}: {r.profit_loss_percent:.2f}%")
        
        return routes
    
    def _calculate_rub_usd_amd(self, start_amount: float) -> ArbitrageRoute:
        """RUB → USD → AMD через Bybit"""
        try:
            print(f"\nРасчет RUB → USD → AMD:")
            print(f"  Начальная сумма: {start_amount} RUB")
            
            # Шаг 1: RUB → USD (продаем рубли за доллары)
            usd_rate = self._find_rate(Currency.USD, Currency.RUB, ExchangeType.BYBIT_P2P)
            if not usd_rate:
                print("  ❌ Не найден курс USD/RUB")
                return None
                
            # Покупаем доллары за рубли (обратная операция)
            usd_buy_rate = 1.0 / usd_rate.sell_rate if usd_rate.sell_rate > 0 else 0
            print(f"  Курс покупки USD: {usd_buy_rate:.4f} USD за 1 RUB")
            
            # Применяем комиссию Bybit
            commission1 = start_amount * 0.001  # 0.1%
            amount_after_comm1 = start_amount - commission1
            usd_amount = amount_after_comm1 * usd_buy_rate
            print(f"  После покупки USD: {usd_amount:.2f} USD (комиссия: {commission1:.2f} RUB)")
            
            # Шаг 2: USD → AMD (продаем доллары за драмы)
            amd_rate = self._find_rate(Currency.USD, Currency.AMD, ExchangeType.BYBIT_P2P)
            if not amd_rate:
                print("  ❌ Не найден курс USD/AMD")
                return None
                
            print(f"  Курс продажи USD→AMD: {amd_rate.sell_rate:.2f} AMD за 1 USD")
            
            # Применяем комиссию Bybit
            commission2 = usd_amount * 0.001  # 0.1%
            amount_after_comm2 = usd_amount - commission2
            final_amount = amount_after_comm2 * amd_rate.sell_rate
            print(f"  Итоговая сумма: {final_amount:.2f} AMD (комиссия: {commission2:.4f} USD)")
            
            # Рассчитываем прибыль (нужно сравнивать в одной валюте)
            # Для этого переведем итоговую сумму обратно в рубли
            final_in_rub = final_amount / amd_rate.sell_rate / usd_buy_rate if (amd_rate.sell_rate > 0 and usd_buy_rate > 0) else 0
            profit_loss = final_in_rub - start_amount
            profit_percent = (profit_loss / start_amount) * 100 if start_amount > 0 else 0
            
            print(f"  Эквивалент в RUB: {final_in_rub:.2f}")
            print(f"  Прибыль/убыток: {profit_loss:.2f} RUB ({profit_percent:.2f}%)")
            
            return ArbitrageRoute(
                steps=[],
                start_currency=Currency.RUB,
                start_amount=start_amount,
                final_currency=Currency.AMD,
                final_amount=final_amount,
                profit_loss=profit_loss,
                profit_loss_percent=profit_percent,
                total_commission=commission1 + (commission2 * usd_buy_rate * amd_rate.sell_rate)
            )
            
        except Exception as e:
            print(f"  ❌ Ошибка в расчете RUB→USD→AMD: {e}")
            return None
    
    def _calculate_rub_amd_direct(self, start_amount: float) -> ArbitrageRoute:
        """RUB → AMD через обменник"""
        try:
            print(f"\nРасчет RUB → AMD (прямо):")
            print(f"  Начальная сумма: {start_amount} RUB")
            
            # Ищем прямой курс RUB → AMD
            rate = self._find_rate(Currency.RUB, Currency.AMD, ExchangeType.EXCHANGER)
            if not rate:
                print("  ❌ Не найден курс RUB/AMD")
                return None
                
            print(f"  Курс обмена: {rate.sell_rate:.4f} AMD за 1 RUB")
            
            # Применяем комиссию обменника (1%)
            commission = start_amount * 0.01
            amount_after_comm = start_amount - commission
            final_amount = amount_after_comm * rate.sell_rate
            print(f"  Итоговая сумма: {final_amount:.2f} AMD (комиссия: {commission:.2f} RUB)")
            
            # Прибыль в рублевом эквиваленте
            final_in_rub = final_amount / rate.sell_rate if rate.sell_rate > 0 else 0
            profit_loss = final_in_rub - start_amount
            profit_percent = (profit_loss / start_amount) * 100 if start_amount > 0 else 0
            
            print(f"  Эквивалент в RUB: {final_in_rub:.2f}")
            print(f"  Прибыль/убыток: {profit_loss:.2f} RUB ({profit_percent:.2f}%)")
            
            return ArbitrageRoute(
                steps=[],
                start_currency=Currency.RUB,
                start_amount=start_amount,
                final_currency=Currency.AMD,
                final_amount=final_amount,
                profit_loss=profit_loss,
                profit_loss_percent=profit_percent,
                total_commission=commission
            )
            
        except Exception as e:
            print(f"  ❌ Ошибка в расчете RUB→AMD: {e}")
            return None
    
    def _calculate_amd_usd_rub(self, start_amount: float) -> ArbitrageRoute:
        """AMD → USD → RUB через Bybit"""
        try:
            print(f"\nРасчет AMD → USD → RUB:")
            print(f"  Начальная сумма: {start_amount} AMD")
            
            # Шаг 1: AMD → USD
            usd_amd_rate = self._find_rate(Currency.USD, Currency.AMD, ExchangeType.BYBIT_P2P)
            if not usd_amd_rate:
                print("  ❌ Не найден курс USD/AMD")
                return None
                
            # Продаем драмы за доллары (обратная операция)
            amd_to_usd_rate = 1.0 / usd_amd_rate.buy_rate if usd_amd_rate.buy_rate > 0 else 0
            print(f"  Курс продажи AMD: {amd_to_usd_rate:.6f} USD за 1 AMD")
            
            commission1 = start_amount * 0.001
            amount_after_comm1 = start_amount - commission1
            usd_amount = amount_after_comm1 * amd_to_usd_rate
            print(f"  После продажи AMD: {usd_amount:.4f} USD")
            
            # Шаг 2: USD → RUB
            usd_rub_rate = self._find_rate(Currency.USD, Currency.RUB, ExchangeType.BYBIT_P2P)
            if not usd_rub_rate:
                print("  ❌ Не найден курс USD/RUB")
                return None
                
            print(f"  Курс продажи USD: {usd_rub_rate.sell_rate:.2f} RUB за 1 USD")
            
            commission2 = usd_amount * 0.001
            amount_after_comm2 = usd_amount - commission2
            final_amount = amount_after_comm2 * usd_rub_rate.sell_rate
            print(f"  Итоговая сумма: {final_amount:.2f} RUB")
            
            profit_loss = final_amount - start_amount
            profit_percent = (profit_loss / start_amount) * 100 if start_amount > 0 else 0
            
            print(f"  Прибыль/убыток: {profit_loss:.2f} ({profit_percent:.2f}%)")
            
            return ArbitrageRoute(
                steps=[],
                start_currency=Currency.AMD,
                start_amount=start_amount,
                final_currency=Currency.RUB,
                final_amount=final_amount,
                profit_loss=profit_loss,
                profit_loss_percent=profit_percent,
                total_commission=commission1 + commission2
            )
            
        except Exception as e:
            print(f"  ❌ Ошибка в расчете AMD→USD→RUB: {e}")
            return None
    
    def _calculate_amd_rub_direct(self, start_amount: float) -> ArbitrageRoute:
        """AMD → RUB через обменник"""
        try:
            print(f"\nРасчет AMD → RUB (прямо):")
            print(f"  Начальная сумма: {start_amount} AMD")
            
            # Ищем обратный курс AMD → RUB
            rate = self._find_rate(Currency.RUB, Currency.AMD, ExchangeType.EXCHANGER)
            if not rate:
                print("  ❌ Не найден курс RUB/AMD")
                return None
                
            # Обратный курс
            amd_to_rub_rate = 1.0 / rate.sell_rate if rate.sell_rate > 0 else 0
            print(f"  Курс обмена: {amd_to_rub_rate:.6f} RUB за 1 AMD")
            
            commission = start_amount * 0.01
            amount_after_comm = start_amount - commission
            final_amount = amount_after_comm * amd_to_rub_rate
            print(f"  Итоговая сумма: {final_amount:.2f} RUB")
            
            profit_loss = final_amount - start_amount
            profit_percent = (profit_loss / start_amount) * 100 if start_amount > 0 else 0
            
            print(f"  Прибыль/убыток: {profit_loss:.2f} ({profit_percent:.2f}%)")
            
            return ArbitrageRoute(
                steps=[],
                start_currency=Currency.AMD,
                start_amount=start_amount,
                final_currency=Currency.RUB,
                final_amount=final_amount,
                profit_loss=profit_loss,
                profit_loss_percent=profit_percent,
                total_commission=commission
            )
            
        except Exception as e:
            print(f"  ❌ Ошибка в расчете AMD→RUB: {e}")
            return None
    
    def _find_rate(self, from_currency: Currency, to_currency: Currency, platform: ExchangeType) -> ExchangeRate:
        """Находит курс обмена"""
        for rate in self.rates.values():
            if (rate.from_currency == from_currency and 
                rate.to_currency == to_currency and 
                rate.platform == platform):
                return rate
        return None
