"""
Максимально простой и надежный интерфейс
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
from src.calculations.simple_calculator import SimpleArbitrageCalculator


class SimpleArbitrageUI:
    """Простой надежный интерфейс"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Арбитражный калькулятор")
        self.root.geometry("1400x900")
        self.root.configure(bg='white')
        
        # Данные
        self.rate_vars = {}
        self.commission_vars = {}
        
        self.create_simple_interface()
        
    def create_simple_interface(self):
        """Создает простой интерфейс"""
        
        # Главный фрейм
        main_frame = tk.Frame(self.root, bg='white')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Заголовок
        title = tk.Label(main_frame, 
                        text="Арбитражный калькулятор",
                        font=('Arial', 24, 'bold'),
                        bg='white')
        title.pack(pady=(0, 20))
        
        # Создаем две колонки
        columns_frame = tk.Frame(main_frame, bg='white')
        columns_frame.pack(fill=tk.BOTH, expand=True)
        
        # Левая колонка - настройки
        left_frame = tk.Frame(columns_frame, bg='lightgray', relief=tk.RAISED, bd=2)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 10), pady=5)
        left_frame.pack_propagate(False)
        left_frame.configure(width=600)
        
        # Правая колонка - результаты
        right_frame = tk.Frame(columns_frame, bg='lightblue', relief=tk.RAISED, bd=2)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, pady=5)
        
        # Заполняем левую колонку
        self.create_settings(left_frame)
        
        # Заполняем правую колонку
        self.create_results(right_frame)
        
    def create_settings(self, parent):
        """Создает настройки"""
        
        # Заголовок
        settings_label = tk.Label(parent, 
                                text="НАСТРОЙКИ",
                                font=('Arial', 16, 'bold'),
                                bg='lightgray')
        settings_label.pack(pady=10)
        
        # Контейнер с прокруткой
        canvas = tk.Canvas(parent, bg='lightgray')
        scrollbar = tk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='lightgray')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Создаем секции
        self.create_balance_simple(scrollable_frame)
        self.create_currency_simple(scrollable_frame)
        self.create_rates_simple(scrollable_frame)
        self.create_commission_simple(scrollable_frame)
        self.create_button_simple(scrollable_frame)
        
        canvas.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        scrollbar.pack(side="right", fill="y")
        
    def create_balance_simple(self, parent):
        """Простая секция баланса"""
        
        # Заголовок
        tk.Label(parent, text="Начальный баланс:", 
                font=('Arial', 14, 'bold'), bg='lightgray').pack(anchor=tk.W, pady=(10, 5))
        
        # RUB
        tk.Label(parent, text="Российская карта (RUB):", 
                font=('Arial', 12), bg='lightgray').pack(anchor=tk.W)
        self.rub_balance_var = tk.StringVar(value="100000")
        tk.Entry(parent, textvariable=self.rub_balance_var, 
                font=('Arial', 12), width=20).pack(anchor=tk.W, pady=(2, 10))
        
        # AMD
        tk.Label(parent, text="Армянская карта (AMD):", 
                font=('Arial', 12), bg='lightgray').pack(anchor=tk.W)
        self.amd_balance_var = tk.StringVar(value="500000")
        tk.Entry(parent, textvariable=self.amd_balance_var, 
                font=('Arial', 12), width=20).pack(anchor=tk.W, pady=(2, 10))
        
    def create_currency_simple(self, parent):
        """Простая секция валюты"""
        
        # Заголовок
        tk.Label(parent, text="Параметры расчета:", 
                font=('Arial', 14, 'bold'), bg='lightgray').pack(anchor=tk.W, pady=(10, 5))
        
        # Выбор валюты
        tk.Label(parent, text="Начальная валюта:", 
                font=('Arial', 12), bg='lightgray').pack(anchor=tk.W)
        
        self.start_currency_var = tk.StringVar(value="RUB")
        radio_frame = tk.Frame(parent, bg='lightgray')
        radio_frame.pack(anchor=tk.W, pady=(2, 10))
        
        tk.Radiobutton(radio_frame, text="RUB", variable=self.start_currency_var, 
                      value="RUB", bg='lightgray', font=('Arial', 11)).pack(side=tk.LEFT, padx=(0, 20))
        tk.Radiobutton(radio_frame, text="AMD", variable=self.start_currency_var, 
                      value="AMD", bg='lightgray', font=('Arial', 11)).pack(side=tk.LEFT)
        
        # Сумма
        tk.Label(parent, text="Сумма для расчета:", 
                font=('Arial', 12), bg='lightgray').pack(anchor=tk.W)
        self.start_amount_var = tk.StringVar(value="10000")
        tk.Entry(parent, textvariable=self.start_amount_var, 
                font=('Arial', 12), width=20).pack(anchor=tk.W, pady=(2, 10))
        
    def create_rates_simple(self, parent):
        """Простая секция курсов"""
        
        # Заголовок
        tk.Label(parent, text="Курсы обмена:", 
                font=('Arial', 14, 'bold'), bg='lightgray').pack(anchor=tk.W, pady=(10, 5))
        
        rates_data = [
            ("Покупка 1$ за рубли (Bybit):", "USD_RUB_BYBIT_BUY", "95.5"),
            ("Продажа 1$ за рубли (Bybit):", "USD_RUB_BYBIT_SELL", "96.0"),
            ("Покупка 1$ за драмы (Bybit):", "USD_AMD_BYBIT_BUY", "385"),
            ("Продажа 1$ за драмы (Bybit):", "USD_AMD_BYBIT_SELL", "387"),
            ("Покупка 1$ за рубли (Обменник):", "USD_RUB_EXCHANGER", "95.8"),
            ("Покупка драм за 1 рубль:", "RUB_AMD_EXCHANGER", "4.03"),
        ]
        
        for label_text, key, default_value in rates_data:
            tk.Label(parent, text=label_text, 
                    font=('Arial', 11), bg='lightgray').pack(anchor=tk.W)
            
            self.rate_vars[key] = tk.StringVar(value=default_value)
            tk.Entry(parent, textvariable=self.rate_vars[key], 
                    font=('Arial', 11), width=15).pack(anchor=tk.W, pady=(2, 8))
        
    def create_commission_simple(self, parent):
        """Простая секция комиссий"""
        
        # Заголовок
        tk.Label(parent, text="Комиссии (%):", 
                font=('Arial', 14, 'bold'), bg='lightgray').pack(anchor=tk.W, pady=(10, 5))
        
        commissions_data = [
            ("Bybit P2P:", "BYBIT", "0.1"),
            ("Обменники:", "EXCHANGER", "1.0"),
            ("Российская карта:", "RU_CARD", "0.0"),
            ("Армянская карта:", "AM_CARD", "0.0"),
        ]
        
        for label_text, key, default_value in commissions_data:
            tk.Label(parent, text=label_text, 
                    font=('Arial', 11), bg='lightgray').pack(anchor=tk.W)
            
            self.commission_vars[key] = tk.StringVar(value=default_value)
            tk.Entry(parent, textvariable=self.commission_vars[key], 
                    font=('Arial', 11), width=10).pack(anchor=tk.W, pady=(2, 8))
        
    def create_button_simple(self, parent):
        """Простая кнопка"""
        
        # Большая красивая кнопка
        calc_button = tk.Button(parent,
                              text="РАССЧИТАТЬ АРБИТРАЖ",
                              command=self.calculate_arbitrage,
                              font=('Arial', 16, 'bold'),
                              bg='green',
                              fg='white',
                              pady=15,
                              cursor='hand2')
        calc_button.pack(fill=tk.X, padx=20, pady=20)
        
    def create_results(self, parent):
        """Создает результаты"""
        
        # Заголовок
        results_label = tk.Label(parent, 
                               text="РЕЗУЛЬТАТЫ",
                               font=('Arial', 16, 'bold'),
                               bg='lightblue')
        results_label.pack(pady=10)
        
        # Таблица
        table_frame = tk.Frame(parent, bg='lightblue')
        table_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        columns = ("Маршрут", "Итого", "Прибыль", "%", "Комиссия")
        self.results_tree = ttk.Treeview(table_frame, 
                                        columns=columns, 
                                        show='headings',
                                        height=20)
        
        # Настройка колонок
        for col in columns:
            self.results_tree.heading(col, text=col)
            self.results_tree.column(col, width=150, anchor=tk.CENTER)
        
        # Скроллбар
        scrollbar_results = ttk.Scrollbar(table_frame, 
                                        orient=tk.VERTICAL, 
                                        command=self.results_tree.yview)
        self.results_tree.configure(yscrollcommand=scrollbar_results.set)
        
        self.results_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar_results.pack(side=tk.RIGHT, fill=tk.Y)
        
    def calculate_arbitrage(self):
        """Рассчитывает арбитраж"""
        try:
            print("Начинаем расчет...")
            
            settings = self.collect_settings()
            calculator = SimpleArbitrageCalculator(settings)
            routes = calculator.calculate_routes()
            self.display_results(routes)
            
            print(f"Расчет завершен. Найдено маршрутов: {len(routes)}")
            
        except Exception as e:
            print(f"Ошибка: {e}")
            messagebox.showerror("Ошибка", f"Ошибка при расчете:\n{str(e)}")
    
    def collect_settings(self) -> CalculationSettings:
        """Собирает настройки"""
        
        # Баланс
        balance = Balance(
            rub_amount=float(self.rub_balance_var.get().replace(',', '')),
            amd_amount=float(self.amd_balance_var.get().replace(',', ''))
        )
        
        # Валюта и сумма
        start_currency = Currency(self.start_currency_var.get())
        start_amount = float(self.start_amount_var.get().replace(',', ''))
        
        # Курсы обмена
        exchange_rates = {}
        
        usd_rub_buy = float(self.rate_vars["USD_RUB_BYBIT_BUY"].get())
        usd_rub_sell = float(self.rate_vars["USD_RUB_BYBIT_SELL"].get())
        exchange_rates["USD_RUB_BYBIT_P2P"] = ExchangeRate(
            Currency.USD, Currency.RUB, usd_rub_buy, usd_rub_sell, ExchangeType.BYBIT_P2P
        )
        
        usd_amd_buy = float(self.rate_vars["USD_AMD_BYBIT_BUY"].get())
        usd_amd_sell = float(self.rate_vars["USD_AMD_BYBIT_SELL"].get())
        exchange_rates["USD_AMD_BYBIT_P2P"] = ExchangeRate(
            Currency.USD, Currency.AMD, usd_amd_buy, usd_amd_sell, ExchangeType.BYBIT_P2P
        )
        
        usd_rub_exch = float(self.rate_vars["USD_RUB_EXCHANGER"].get())
        exchange_rates["USD_RUB_EXCHANGER"] = ExchangeRate(
            Currency.USD, Currency.RUB, usd_rub_exch, usd_rub_exch, ExchangeType.EXCHANGER
        )
        
        rub_amd_exch = float(self.rate_vars["RUB_AMD_EXCHANGER"].get())
        exchange_rates["RUB_AMD_EXCHANGER"] = ExchangeRate(
            Currency.RUB, Currency.AMD, rub_amd_exch, rub_amd_exch, ExchangeType.EXCHANGER
        )
        
        # Комиссии
        commissions = {}
        for platform in ["BYBIT", "EXCHANGER", "RU_CARD", "AM_CARD"]:
            rate = float(self.commission_vars[platform].get())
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
        """Отображает результаты"""
        
        print("Отображаем результаты...")
        
        # Очистка
        for item in self.results_tree.get_children():
            self.results_tree.delete(item)
        
        if not routes:
            self.results_tree.insert("", tk.END, values=(
                "Нет маршрутов", "", "", "", ""
            ))
            return
            
        for i, route in enumerate(routes[:20]):
            route_desc = f"{route.start_currency.value} → {route.final_currency.value}"
            
            if route.profit_loss_percent > 0:
                tag = "profit"
            elif route.profit_loss_percent < 0:
                tag = "loss"  
            else:
                tag = "neutral"
            
            self.results_tree.insert("", tk.END, values=(
                route_desc,
                f"{route.final_amount:.2f}",
                f"{route.profit_loss:+.2f}",
                f"{route.profit_loss_percent:+.2f}%",
                f"{route.total_commission:.2f}"
            ), tags=(tag,))
        
        # Цвета
        self.results_tree.tag_configure("profit", background='lightgreen')
        self.results_tree.tag_configure("loss", background='lightcoral')
        self.results_tree.tag_configure("neutral", background='white')
        
        print(f"Отображено {len(routes)} маршрутов")
        
    def run(self):
        """Запускает приложение"""
        self.root.mainloop()


if __name__ == "__main__":
    app = SimpleArbitrageUI()
    app.run()
