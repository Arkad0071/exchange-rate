"""
Улучшенное окно приложения арбитражного калькулятора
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


class ModernArbitrageGUI:
    """Современный интерфейс арбитражного калькулятора"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("💰 Арбитражный калькулятор v2.0")
        self.root.geometry("1400x900")
        
        # Современные цвета
        self.colors = {
            'bg': '#f8f9fa',
            'primary': '#007bff',
            'success': '#28a745',
            'danger': '#dc3545',
            'warning': '#ffc107',
            'light': '#ffffff',
            'dark': '#343a40',
            'muted': '#6c757d'
        }
        
        self.root.configure(bg=self.colors['bg'])
        
        # Настройка стилей
        self.setup_styles()
        
        # Данные
        self.exchange_rates = {}
        self.commissions = {}
        self.balance = Balance()
        
        self.create_widgets()
        
    def setup_styles(self):
        """Настройка современных стилей"""
        style = ttk.Style()
        
        # Основной стиль
        style.theme_use('clam')
        
        # Стиль для кнопок
        style.configure('Primary.TButton',
                       font=('Segoe UI', 10, 'bold'),
                       padding=(20, 10))
        
        # Стиль для заголовков
        style.configure('Heading.TLabel',
                       font=('Segoe UI', 14, 'bold'),
                       foreground=self.colors['dark'])
        
        # Стиль для подзаголовков
        style.configure('Subheading.TLabel',
                       font=('Segoe UI', 11, 'bold'),
                       foreground=self.colors['primary'])
        
        # Стиль для обычного текста
        style.configure('Normal.TLabel',
                       font=('Segoe UI', 9),
                       foreground=self.colors['dark'])
        
        # Стиль для входных полей
        style.configure('Modern.TEntry',
                       font=('Segoe UI', 9),
                       padding=5)
        
    def create_widgets(self):
        """Создает улучшенные виджеты"""
        # Главный контейнер с отступами
        main_container = tk.Frame(self.root, bg=self.colors['bg'])
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Заголовок приложения
        header_frame = tk.Frame(main_container, bg=self.colors['bg'])
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = ttk.Label(header_frame, 
                               text="💰 Арбитражный калькулятор",
                               style='Heading.TLabel')
        title_label.pack()
        
        subtitle_label = ttk.Label(header_frame,
                                 text="Расчет выгоды арбитражных операций между картами, P2P и обменниками",
                                 style='Normal.TLabel')
        subtitle_label.pack(pady=(5, 0))
        
        # Основная рабочая область
        content_frame = tk.Frame(main_container, bg=self.colors['bg'])
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Левая панель - настройки (40% ширины)
        self.create_settings_panel(content_frame)
        
        # Правая панель - результаты (60% ширины)
        self.create_results_panel(content_frame)
        
    def create_settings_panel(self, parent):
        """Создает красивую панель настроек"""
        settings_frame = tk.Frame(parent, bg=self.colors['light'], relief=tk.RAISED, bd=1)
        settings_frame.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 10), pady=5)
        settings_frame.pack_propagate(False)
        settings_frame.configure(width=500)
        
        # Заголовок панели
        header = tk.Frame(settings_frame, bg=self.colors['primary'], height=50)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        ttk.Label(header, text="⚙️ Настройки", 
                 font=('Segoe UI', 12, 'bold'),
                 foreground='white', background=self.colors['primary']).pack(pady=15)
        
        # Контент с прокруткой
        canvas = tk.Canvas(settings_frame, bg=self.colors['light'])
        scrollbar = ttk.Scrollbar(settings_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=self.colors['light'])
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Создаем секции настроек
        self.create_balance_section(scrollable_frame)
        self.create_currency_section(scrollable_frame)
        self.create_rates_section(scrollable_frame)
        self.create_commission_section(scrollable_frame)
        self.create_calculate_section(scrollable_frame)
        
        canvas.pack(side="left", fill="both", expand=True, padx=20, pady=10)
        scrollbar.pack(side="right", fill="y")
        
    def create_balance_section(self, parent):
        """Секция начального баланса"""
        section = self.create_section(parent, "💳 Начальный баланс")
        
        # RUB баланс
        rub_frame = tk.Frame(section, bg=self.colors['light'])
        rub_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(rub_frame, text="🇷🇺 Российская карта (RUB):", style='Normal.TLabel').pack(anchor=tk.W)
        self.rub_balance_var = tk.StringVar(value="100000")
        rub_entry = ttk.Entry(rub_frame, textvariable=self.rub_balance_var, 
                             style='Modern.TEntry', width=20)
        rub_entry.pack(anchor=tk.W, pady=(2, 0))
        
        # AMD баланс
        amd_frame = tk.Frame(section, bg=self.colors['light'])
        amd_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(amd_frame, text="🇦🇲 Армянская карта (AMD):", style='Normal.TLabel').pack(anchor=tk.W)
        self.amd_balance_var = tk.StringVar(value="500000")
        amd_entry = ttk.Entry(amd_frame, textvariable=self.amd_balance_var, 
                             style='Modern.TEntry', width=20)
        amd_entry.pack(anchor=tk.W, pady=(2, 0))
        
    def create_currency_section(self, parent):
        """Секция выбора валюты"""
        section = self.create_section(parent, "🎯 Параметры расчета")
        
        # Выбор начальной валюты
        currency_frame = tk.Frame(section, bg=self.colors['light'])
        currency_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(currency_frame, text="Начальная валюта:", style='Normal.TLabel').pack(anchor=tk.W)
        
        self.start_currency_var = tk.StringVar(value="RUB")
        radio_frame = tk.Frame(currency_frame, bg=self.colors['light'])
        radio_frame.pack(anchor=tk.W, pady=(5, 0))
        
        ttk.Radiobutton(radio_frame, text="🇷🇺 Рубли (RUB)", 
                       variable=self.start_currency_var, value="RUB").pack(side=tk.LEFT, padx=(0, 20))
        ttk.Radiobutton(radio_frame, text="🇦🇲 Драмы (AMD)", 
                       variable=self.start_currency_var, value="AMD").pack(side=tk.LEFT)
        
        # Сумма для расчета
        amount_frame = tk.Frame(section, bg=self.colors['light'])
        amount_frame.pack(fill=tk.X, pady=(10, 5))
        
        ttk.Label(amount_frame, text="Сумма для расчета:", style='Normal.TLabel').pack(anchor=tk.W)
        self.start_amount_var = tk.StringVar(value="10000")
        amount_entry = ttk.Entry(amount_frame, textvariable=self.start_amount_var, 
                               style='Modern.TEntry', width=20)
        amount_entry.pack(anchor=tk.W, pady=(2, 0))
        
    def create_rates_section(self, parent):
        """Секция курсов обмена"""
        section = self.create_section(parent, "📈 Курсы обмена")
        
        # Пояснение
        ttk.Label(section, text="💡 Введите актуальные курсы с бирж и обменников",
                 font=('Segoe UI', 8), foreground=self.colors['muted']).pack(anchor=tk.W, pady=(0, 10))
        
        self.rate_vars = {}
        
        rates_data = [
            ("💵 Покупаю 1$ за рубли (Bybit P2P)", "USD_RUB_BYBIT_BUY", "95.5", "🟢"),
            ("💵 Продаю 1$ за рубли (Bybit P2P)", "USD_RUB_BYBIT_SELL", "96.0", "🔴"),
            ("💵 Покупаю 1$ за драмы (Bybit P2P)", "USD_AMD_BYBIT_BUY", "385", "🟢"),
            ("💵 Продаю 1$ за драмы (Bybit P2P)", "USD_AMD_BYBIT_SELL", "387", "🔴"),
            ("🏪 Покупаю 1$ за рубли (Обменник)", "USD_RUB_EXCHANGER", "95.8", "🔄"),
            ("🏪 Покупаю 1$ за драмы (Обменник)", "USD_AMD_EXCHANGER", "386", "🔄"),
            ("🔄 Покупаю драм за 1 рубль (Обменник)", "RUB_AMD_EXCHANGER", "4.03", "🔄"),
        ]
        
        for label, key, default, icon in rates_data:
            rate_frame = tk.Frame(section, bg=self.colors['light'])
            rate_frame.pack(fill=tk.X, pady=3)
            
            ttk.Label(rate_frame, text=f"{icon} {label}:", 
                     font=('Segoe UI', 9)).pack(anchor=tk.W)
            
            self.rate_vars[key] = tk.StringVar(value=default)
            rate_entry = ttk.Entry(rate_frame, textvariable=self.rate_vars[key], 
                                 style='Modern.TEntry', width=15)
            rate_entry.pack(anchor=tk.W, pady=(2, 0))
            
    def create_commission_section(self, parent):
        """Секция комиссий"""
        section = self.create_section(parent, "💸 Комиссии (%)")
        
        self.commission_vars = {}
        
        commissions_data = [
            ("📱 Bybit P2P", "BYBIT", "0.1", "🟦"),
            ("🏪 Обменники", "EXCHANGER", "1.0", "🟨"),
            ("🇷🇺 Российская карта", "RU_CARD", "0.0", "🟢"),
            ("🇦🇲 Армянская карта", "AM_CARD", "0.0", "🟢"),
        ]
        
        for label, key, default, icon in commissions_data:
            comm_frame = tk.Frame(section, bg=self.colors['light'])
            comm_frame.pack(fill=tk.X, pady=3)
            
            ttk.Label(comm_frame, text=f"{icon} {label}:", 
                     font=('Segoe UI', 9)).pack(anchor=tk.W)
            
            self.commission_vars[key] = tk.StringVar(value=default)
            comm_entry = ttk.Entry(comm_frame, textvariable=self.commission_vars[key], 
                                 style='Modern.TEntry', width=10)
            comm_entry.pack(anchor=tk.W, pady=(2, 0))
            
    def create_calculate_section(self, parent):
        """Секция кнопки расчета"""
        section = tk.Frame(parent, bg=self.colors['light'])
        section.pack(fill=tk.X, pady=20)
        
        calculate_btn = tk.Button(section, 
                                text="🚀 РАССЧИТАТЬ АРБИТРАЖ",
                                command=self.calculate_arbitrage,
                                bg=self.colors['success'],
                                fg='white',
                                font=('Segoe UI', 11, 'bold'),
                                relief=tk.FLAT,
                                bd=0,
                                pady=15,
                                cursor='hand2')
        calculate_btn.pack(fill=tk.X)
        
        # Эффект hover
        def on_enter(e):
            calculate_btn.config(bg='#218838')
        def on_leave(e):
            calculate_btn.config(bg=self.colors['success'])
            
        calculate_btn.bind("<Enter>", on_enter)
        calculate_btn.bind("<Leave>", on_leave)
        
    def create_results_panel(self, parent):
        """Создает панель результатов"""
        results_frame = tk.Frame(parent, bg=self.colors['light'], relief=tk.RAISED, bd=1)
        results_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, pady=5)
        
        # Заголовок панели
        header = tk.Frame(results_frame, bg=self.colors['primary'], height=50)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        ttk.Label(header, text="📊 Результаты арбитража", 
                 font=('Segoe UI', 12, 'bold'),
                 foreground='white', background=self.colors['primary']).pack(pady=15)
        
        # Таблица результатов
        table_frame = tk.Frame(results_frame, bg=self.colors['light'])
        table_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        columns = ("🛣️ Маршрут", "💰 Итого", "📈 Прибыль", "📊 %", "💸 Комиссия")
        self.results_tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=25)
        
        # Настройка колонок
        column_widths = [300, 120, 100, 80, 100]
        for i, (col, width) in enumerate(zip(columns, column_widths)):
            self.results_tree.heading(col, text=col)
            self.results_tree.column(col, width=width, anchor=tk.CENTER if i > 0 else tk.W)
        
        # Скроллбары
        v_scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.results_tree.yview)
        h_scrollbar = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL, command=self.results_tree.xview)
        self.results_tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        self.results_tree.grid(row=0, column=0, sticky='nsew')
        v_scrollbar.grid(row=0, column=1, sticky='ns')
        h_scrollbar.grid(row=1, column=0, sticky='ew')
        
        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)
        
    def create_section(self, parent, title):
        """Создает красивую секцию с заголовком"""
        section_frame = tk.Frame(parent, bg=self.colors['light'])
        section_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Заголовок секции
        title_frame = tk.Frame(section_frame, bg='#e9ecef', height=35)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)
        
        ttk.Label(title_frame, text=title, 
                 font=('Segoe UI', 10, 'bold'),
                 background='#e9ecef').pack(pady=8)
        
        # Контент секции
        content_frame = tk.Frame(section_frame, bg=self.colors['light'])
        content_frame.pack(fill=tk.X, padx=15, pady=10)
        
        return content_frame
        
    def calculate_arbitrage(self):
        """Выполняет расчет арбитража"""
        try:
            # Собираем данные из интерфейса
            settings = self.collect_settings()
            
            # Создаем калькулятор и выполняем расчеты
            calculator = SimpleArbitrageCalculator(settings)
            routes = calculator.calculate_routes()
            
            # Отображаем результаты
            self.display_results(routes)
            
        except Exception as e:
            messagebox.showerror("❌ Ошибка", f"Ошибка при расчете:\n{str(e)}")
    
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
        
        # Курсы обмена (используем логику из основного файла)
        exchange_rates = {}
        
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
        
        if not routes:
            self.results_tree.insert("", tk.END, values=(
                "❌ Нет доступных маршрутов", "", "", "", ""
            ))
            return
            
        for i, route in enumerate(routes[:50]):  # Показываем только топ-50
            # Формируем описание маршрута
            if route.steps:
                route_desc = " → ".join([
                    f"{step.from_platform.value.replace('_', ' ')}" 
                    for step in route.steps
                ]) + f" → {route.steps[-1].to_platform.value.replace('_', ' ')}"
            else:
                route_desc = f"{route.start_currency.value} → {route.final_currency.value}"
            
            # Определяем цвет строки и иконки
            if route.profit_loss > 0:
                tag = "profit"
                icon = "✅"
            elif route.profit_loss < 0:
                tag = "loss" 
                icon = "❌"
            else:
                tag = "neutral"
                icon = "➖"
            
            self.results_tree.insert("", tk.END, values=(
                f"{icon} {route_desc}",
                f"{route.final_amount:.2f} {route.final_currency.value}",
                f"{route.profit_loss:+.2f}",
                f"{route.profit_loss_percent:+.2f}%",
                f"{route.total_commission:.2f}"
            ), tags=(tag,))
        
        # Настройка цветов
        self.results_tree.tag_configure("profit", background="#d4edda", foreground="#155724")
        self.results_tree.tag_configure("loss", background="#f8d7da", foreground="#721c24")
        self.results_tree.tag_configure("neutral", background="#f8f9fa", foreground="#495057")
        
    def run(self):
        """Запускает приложение"""
        self.root.mainloop()


if __name__ == "__main__":
    app = ModernArbitrageGUI()
    app.run()
