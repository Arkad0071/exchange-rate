"""
Основное окно приложения арбитражного калькулятора
"""
import tkinter as tk
from tkinter import ttk, messagebox
from typing import Dict, List
import sys
import os

# Добавляем путь к модулям
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from src.models.data_models import (
    Currency, ExchangeType, ExchangeRate, Commission, 
    Balance, CalculationSettings
)
from src.calculations.arbitrage_calculator import ArbitrageCalculator


class ArbitrageCalculatorGUI:
    """Главное окно арбитражного калькулятора"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Арбитражный калькулятор")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')
        
        # Данные
        self.exchange_rates = {}
        self.commissions = {}
        self.balance = Balance()
        
        self.create_widgets()
        
    def create_widgets(self):
        """Создает все виджеты интерфейса"""
        # Главный фрейм
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Настройка сетки
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Заголовок
        title_label = ttk.Label(main_frame, text="Арбитражный калькулятор", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Левая панель - ввод данных
        self.create_input_panel(main_frame)
        
        # Правая панель - результаты
        self.create_results_panel(main_frame)
        
    def create_input_panel(self, parent):
        """Создает панель ввода данных"""
        input_frame = ttk.LabelFrame(parent, text="Настройки", padding="10")
        input_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        
        row = 0
        
        # Начальный баланс
        ttk.Label(input_frame, text="Начальный баланс:", font=('Arial', 12, 'bold')).grid(
            row=row, column=0, columnspan=2, sticky=tk.W, pady=(0, 10)
        )
        row += 1
        
        ttk.Label(input_frame, text="RUB (российская карта):").grid(row=row, column=0, sticky=tk.W)
        self.rub_balance_var = tk.StringVar(value="100000")
        ttk.Entry(input_frame, textvariable=self.rub_balance_var, width=15).grid(row=row, column=1, sticky=tk.W)
        row += 1
        
        ttk.Label(input_frame, text="AMD (армянская карта):").grid(row=row, column=0, sticky=tk.W)
        self.amd_balance_var = tk.StringVar(value="50000")
        ttk.Entry(input_frame, textvariable=self.amd_balance_var, width=15).grid(row=row, column=1, sticky=tk.W)
        row += 1
        
        # Выбор начальной валюты
        ttk.Label(input_frame, text="Начальная валюта:", font=('Arial', 12, 'bold')).grid(
            row=row, column=0, columnspan=2, sticky=tk.W, pady=(20, 10)
        )
        row += 1
        
        self.start_currency_var = tk.StringVar(value="RUB")
        currency_frame = ttk.Frame(input_frame)
        currency_frame.grid(row=row, column=0, columnspan=2, sticky=tk.W)
        
        ttk.Radiobutton(currency_frame, text="RUB", variable=self.start_currency_var, 
                       value="RUB").pack(side=tk.LEFT, padx=(0, 10))
        ttk.Radiobutton(currency_frame, text="AMD", variable=self.start_currency_var, 
                       value="AMD").pack(side=tk.LEFT)
        row += 1
        
        # Сумма для расчета
        ttk.Label(input_frame, text="Сумма для расчета:").grid(row=row, column=0, sticky=tk.W, pady=(10, 0))
        self.start_amount_var = tk.StringVar(value="10000")
        ttk.Entry(input_frame, textvariable=self.start_amount_var, width=15).grid(row=row, column=1, sticky=tk.W, pady=(10, 0))
        row += 1
        
        # Курсы обмена
        ttk.Label(input_frame, text="Курсы обмена:", font=('Arial', 12, 'bold')).grid(
            row=row, column=0, columnspan=2, sticky=tk.W, pady=(20, 5)
        )
        row += 1
        
        # Пояснение
        ttk.Label(input_frame, text="(Сколько единиц валюты получаю за 1 единицу той, которую отдаю)", 
                 font=('Arial', 9), foreground='gray').grid(
            row=row, column=0, columnspan=2, sticky=tk.W, pady=(0, 10)
        )
        row += 1
        
        # Создаем поля для курсов
        self.create_exchange_rate_inputs(input_frame, row)
        row += 10
        
        # Комиссии
        ttk.Label(input_frame, text="Комиссии (%):", font=('Arial', 12, 'bold')).grid(
            row=row, column=0, columnspan=2, sticky=tk.W, pady=(20, 10)
        )
        row += 1
        
        self.create_commission_inputs(input_frame, row)
        row += 5
        
        # Кнопка расчета
        calculate_btn = ttk.Button(input_frame, text="Рассчитать", 
                                  command=self.calculate_arbitrage, style='Accent.TButton')
        calculate_btn.grid(row=row, column=0, columnspan=2, pady=(20, 0), sticky=(tk.W, tk.E))
        
    def create_exchange_rate_inputs(self, parent, start_row):
        """Создает поля для ввода курсов обмена"""
        self.rate_vars = {}
        
        rates = [
            ("Покупаю 1$ за ... рублей (Bybit P2P):", "USD_RUB_BYBIT_BUY", "95.5"),
            ("Продаю 1$ за ... рублей (Bybit P2P):", "USD_RUB_BYBIT_SELL", "96.0"),
            ("Покупаю 1$ за ... драмов (Bybit P2P):", "USD_AMD_BYBIT_BUY", "385"),
            ("Продаю 1$ за ... драмов (Bybit P2P):", "USD_AMD_BYBIT_SELL", "387"),
            ("Покупаю 1$ за ... рублей (Обменник):", "USD_RUB_EXCHANGER", "95.8"),
            ("Покупаю 1$ за ... драмов (Обменник):", "USD_AMD_EXCHANGER", "386"),
            ("Покупаю 1 драм за ... рублей (Обменник):", "RUB_AMD_EXCHANGER", "4.03"),
        ]
        
        for i, (label, key, default) in enumerate(rates):
            ttk.Label(parent, text=label).grid(row=start_row + i, column=0, sticky=tk.W)
            self.rate_vars[key] = tk.StringVar(value=default)
            ttk.Entry(parent, textvariable=self.rate_vars[key], width=15).grid(
                row=start_row + i, column=1, sticky=tk.W
            )
    
    def create_commission_inputs(self, parent, start_row):
        """Создает поля для ввода комиссий"""
        self.commission_vars = {}
        
        commissions = [
            ("Bybit P2P:", "BYBIT", "0.1"),
            ("Обменник:", "EXCHANGER", "1.0"),
            ("Российская карта:", "RU_CARD", "0.0"),
            ("Армянская карта:", "AM_CARD", "0.0"),
        ]
        
        for i, (label, key, default) in enumerate(commissions):
            ttk.Label(parent, text=label).grid(row=start_row + i, column=0, sticky=tk.W)
            self.commission_vars[key] = tk.StringVar(value=default)
            ttk.Entry(parent, textvariable=self.commission_vars[key], width=15).grid(
                row=start_row + i, column=1, sticky=tk.W
            )
    
    def create_results_panel(self, parent):
        """Создает панель результатов"""
        results_frame = ttk.LabelFrame(parent, text="Результаты", padding="10")
        results_frame.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
        
        # Таблица результатов
        columns = ("Маршрут", "Итоговая сумма", "Прибыль/Убыток", "Прибыль %", "Комиссия")
        self.results_tree = ttk.Treeview(results_frame, columns=columns, show='headings', height=20)
        
        # Настройка колонок
        for col in columns:
            self.results_tree.heading(col, text=col)
            self.results_tree.column(col, width=150, anchor=tk.CENTER)
        
        # Скроллбар
        scrollbar = ttk.Scrollbar(results_frame, orient=tk.VERTICAL, command=self.results_tree.yview)
        self.results_tree.configure(yscrollcommand=scrollbar.set)
        
        self.results_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
    
    def calculate_arbitrage(self):
        """Выполняет расчет арбитража"""
        try:
            # Собираем данные из интерфейса
            settings = self.collect_settings()
            
            # Создаем калькулятор и выполняем расчеты
            calculator = ArbitrageCalculator(settings)
            routes = calculator.calculate_all_routes()
            
            # Отображаем результаты
            self.display_results(routes)
            
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка при расчете: {str(e)}")
    
    def collect_settings(self) -> CalculationSettings:
        """Собирает настройки из интерфейса"""
        # Баланс
        balance = Balance(
            rub_amount=float(self.rub_balance_var.get()),
            amd_amount=float(self.amd_balance_var.get())
        )
        
        # Начальная валюта и сумма
        start_currency = Currency(self.start_currency_var.get())
        start_amount = float(self.start_amount_var.get())
        
        # Курсы обмена
        exchange_rates = {}
        
        # Создаем курсы из введенных данных
        # USD/RUB Bybit
        usd_rub_buy = float(self.rate_vars["USD_RUB_BYBIT_BUY"].get())
        usd_rub_sell = float(self.rate_vars["USD_RUB_BYBIT_SELL"].get())
        exchange_rates["USD_RUB_BYBIT_P2P"] = ExchangeRate(
            Currency.USD, Currency.RUB, usd_rub_buy, usd_rub_sell, ExchangeType.BYBIT_P2P
        )
        
        # USD/AMD Bybit
        usd_amd_buy = float(self.rate_vars["USD_AMD_BYBIT_BUY"].get())
        usd_amd_sell = float(self.rate_vars["USD_AMD_BYBIT_SELL"].get())
        exchange_rates["USD_AMD_BYBIT_P2P"] = ExchangeRate(
            Currency.USD, Currency.AMD, usd_amd_buy, usd_amd_sell, ExchangeType.BYBIT_P2P
        )
        
        # Обменники
        usd_rub_exch = float(self.rate_vars["USD_RUB_EXCHANGER"].get())
        exchange_rates["USD_RUB_EXCHANGER"] = ExchangeRate(
            Currency.USD, Currency.RUB, usd_rub_exch, usd_rub_exch, ExchangeType.EXCHANGER
        )
        
        usd_amd_exch = float(self.rate_vars["USD_AMD_EXCHANGER"].get())
        exchange_rates["USD_AMD_EXCHANGER"] = ExchangeRate(
            Currency.USD, Currency.AMD, usd_amd_exch, usd_amd_exch, ExchangeType.EXCHANGER
        )
        
        rub_amd_exch = float(self.rate_vars["RUB_AMD_EXCHANGER"].get())
        exchange_rates["RUB_AMD_EXCHANGER"] = ExchangeRate(
            Currency.RUB, Currency.AMD, rub_amd_exch, rub_amd_exch, ExchangeType.EXCHANGER
        )
        
        # Комиссии
        commissions = {}
        for platform in ["BYBIT", "EXCHANGER", "RU_CARD", "AM_CARD"]:
            rate = float(self.commission_vars[platform].get())
            # Создаем комиссии для всех возможных валютных пар
            for from_curr in Currency:
                for to_curr in Currency:
                    if from_curr != to_curr:
                        key = f"{from_curr.value}_{to_curr.value}_{platform}"
                        exchange_type = getattr(ExchangeType, platform) if hasattr(ExchangeType, platform) else ExchangeType.EXCHANGER
                        commissions[key] = Commission(exchange_type, from_curr, to_curr, rate)
        
        return CalculationSettings(
            exchange_rates=exchange_rates,
            commissions=commissions,
            balance=balance,
            start_currency=start_currency,
            start_amount=start_amount
        )
    
    def display_results(self, routes: List):
        """Отображает результаты в таблице"""
        # Очищаем таблицу
        for item in self.results_tree.get_children():
            self.results_tree.delete(item)
        
        # Добавляем результаты
        if not routes:
            self.results_tree.insert("", tk.END, values=(
                "Нет доступных маршрутов", "", "", "", ""
            ))
            return
            
        for i, route in enumerate(routes[:50]):  # Показываем только топ-50
            # Формируем описание маршрута
            if route.steps:
                route_desc = " → ".join([
                    f"{step.from_platform.value}({step.from_currency.value})" 
                    for step in route.steps
                ]) + f" → {route.steps[-1].to_platform.value}({route.final_currency.value})"
            else:
                route_desc = f"{route.start_currency.value} → {route.final_currency.value}"
            
            # Определяем цвет строки
            if route.profit_loss > 0:
                tag = "profit"
            elif route.profit_loss < 0:
                tag = "loss"
            else:
                tag = "neutral"
            
            self.results_tree.insert("", tk.END, values=(
                route_desc,
                f"{route.final_amount:.2f} {route.final_currency.value}",
                f"{route.profit_loss:.2f}",
                f"{route.profit_loss_percent:.2f}%",
                f"{route.total_commission:.2f}"
            ), tags=(tag,))
        
        # Настройка цветов
        self.results_tree.tag_configure("profit", background="#e8f5e8")
        self.results_tree.tag_configure("loss", background="#ffe8e8")
        self.results_tree.tag_configure("neutral", background="#f8f8f8")
    
    def run(self):
        """Запускает приложение"""
        self.root.mainloop()


if __name__ == "__main__":
    app = ArbitrageCalculatorGUI()
    app.run()
