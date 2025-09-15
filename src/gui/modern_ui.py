"""
Современный минималистичный интерфейс 2025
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


class ModernMinimalUI:
    """Современный минималистичный интерфейс арбитражного калькулятора"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Арбитражный калькулятор")
        self.root.geometry("1600x1000")
        
        # Современная цветовая схема 2025
        self.colors = {
            'bg': '#fafafa',           # Очень светлый серый фон
            'card': '#ffffff',         # Белые карточки
            'primary': '#2563eb',      # Современный синий
            'success': '#10b981',      # Современный зеленый
            'danger': '#ef4444',       # Современный красный
            'warning': '#f59e0b',      # Современный оранжевый
            'text_primary': '#111827', # Почти черный текст
            'text_secondary': '#6b7280', # Серый текст
            'border': '#e5e7eb',       # Светлая граница
            'hover': '#f3f4f6'         # Hover эффект
        }
        
        self.root.configure(bg=self.colors['bg'])
        
        # Настройка современных стилей
        self.setup_modern_styles()
        
        # Данные
        self.exchange_rates = {}
        self.commissions = {}
        self.balance = Balance()
        
        self.create_modern_layout()
        
    def setup_modern_styles(self):
        """Настройка современных стилей"""
        style = ttk.Style()
        
        # Современная тема
        style.theme_use('clam')
        
        # Стиль для карточек
        style.configure('Card.TFrame',
                       background=self.colors['card'],
                       relief='flat',
                       borderwidth=1)
        
        # Стиль для современных кнопок
        style.configure('Modern.TButton',
                       font=('Inter', 10, 'normal'),
                       padding=(24, 12),
                       relief='flat',
                       borderwidth=0)
        
        # Стиль для primary кнопки
        style.configure('Primary.TButton',
                       font=('Inter', 11, 'bold'),
                       padding=(32, 16),
                       relief='flat',
                       borderwidth=0)
        
        # Стиль для современных входных полей
        style.configure('Modern.TEntry',
                       font=('Inter', 10),
                       padding=(12, 8),
                       relief='flat',
                       borderwidth=1,
                       focuscolor='none')
        
        # Стиль для меток
        style.configure('Title.TLabel',
                       font=('Inter', 24, 'bold'),
                       background=self.colors['bg'],
                       foreground=self.colors['text_primary'])
        
        style.configure('Heading.TLabel',
                       font=('Inter', 16, 'bold'),
                       background=self.colors['card'],
                       foreground=self.colors['text_primary'])
        
        style.configure('Subheading.TLabel',
                       font=('Inter', 12, 'bold'),
                       background=self.colors['card'],
                       foreground=self.colors['text_primary'])
        
        style.configure('Body.TLabel',
                       font=('Inter', 10),
                       background=self.colors['card'],
                       foreground=self.colors['text_secondary'])
        
        style.configure('Caption.TLabel',
                       font=('Inter', 9),
                       background=self.colors['card'],
                       foreground=self.colors['text_secondary'])
        
    def create_modern_layout(self):
        """Создает современную раскладку"""
        # Главный контейнер с отступами
        main_container = tk.Frame(self.root, bg=self.colors['bg'])
        main_container.pack(fill=tk.BOTH, expand=True, padx=40, pady=40)
        
        # Заголовок приложения
        self.create_header(main_container)
        
        # Основной контент в виде сетки
        content_container = tk.Frame(main_container, bg=self.colors['bg'])
        content_container.pack(fill=tk.BOTH, expand=True, pady=(32, 0))
        
        # Левая панель - настройки
        self.create_settings_card(content_container)
        
        # Правая панель - результаты
        self.create_results_card(content_container)
        
    def create_header(self, parent):
        """Создает современный заголовок"""
        header_frame = tk.Frame(parent, bg=self.colors['bg'])
        header_frame.pack(fill=tk.X, pady=(0, 24))
        
        # Заголовок
        title = ttk.Label(header_frame, 
                         text="Арбитражный калькулятор",
                         style='Title.TLabel')
        title.pack(anchor=tk.W)
        
        # Подзаголовок
        subtitle = ttk.Label(header_frame,
                           text="Расчет выгоды арбитражных операций между валютами",
                           font=('Inter', 14),
                           background=self.colors['bg'],
                           foreground=self.colors['text_secondary'])
        subtitle.pack(anchor=tk.W, pady=(4, 0))
        
    def create_settings_card(self, parent):
        """Создает карточку настроек"""
        # Левая колонка
        settings_container = tk.Frame(parent, bg=self.colors['bg'])
        settings_container.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 20))
        settings_container.pack_propagate(False)
        settings_container.configure(width=600)
        
        # Карточка настроек
        settings_card = tk.Frame(settings_container, 
                               bg=self.colors['card'],
                               relief='flat',
                               bd=0)
        settings_card.pack(fill=tk.BOTH, padx=2, pady=2)
        
        # Добавляем тень с помощью рамки
        shadow_frame = tk.Frame(settings_container,
                              bg='#00000008',
                              relief='flat')
        shadow_frame.place(in_=settings_card, x=4, y=4,
                          relwidth=1, relheight=1)
        settings_card.lift()
        
        # Внутренний контент с отступами
        content = tk.Frame(settings_card, bg=self.colors['card'])
        content.pack(fill=tk.BOTH, expand=True, padx=32, pady=32)
        
        # Заголовок секции
        ttk.Label(content, text="Настройки", style='Heading.TLabel').pack(anchor=tk.W, pady=(0, 24))
        
        # Секции
        self.create_balance_section_modern(content)
        self.create_currency_section_modern(content)
        self.create_rates_section_modern(content)
        self.create_commission_section_modern(content)
        self.create_calculate_button_modern(content)
        
    def create_balance_section_modern(self, parent):
        """Современная секция баланса"""
        section = tk.Frame(parent, bg=self.colors['card'])
        section.pack(fill=tk.X, pady=(0, 32))
        
        # Заголовок секции
        ttk.Label(section, text="Начальный баланс", style='Subheading.TLabel').pack(anchor=tk.W)
        ttk.Label(section, text="Укажите доступные средства на картах", 
                 style='Caption.TLabel').pack(anchor=tk.W, pady=(2, 16))
        
        # RUB баланс
        rub_container = tk.Frame(section, bg=self.colors['card'])
        rub_container.pack(fill=tk.X, pady=(0, 16))
        
        ttk.Label(rub_container, text="Российская карта (RUB)", 
                 style='Body.TLabel').pack(anchor=tk.W, pady=(0, 4))
        
        self.rub_balance_var = tk.StringVar(value="100,000")
        rub_entry = ttk.Entry(rub_container, textvariable=self.rub_balance_var, 
                             style='Modern.TEntry', width=25)
        rub_entry.pack(anchor=tk.W)
        
        # AMD баланс
        amd_container = tk.Frame(section, bg=self.colors['card'])
        amd_container.pack(fill=tk.X)
        
        ttk.Label(amd_container, text="Армянская карта (AMD)", 
                 style='Body.TLabel').pack(anchor=tk.W, pady=(0, 4))
        
        self.amd_balance_var = tk.StringVar(value="500,000")
        amd_entry = ttk.Entry(amd_container, textvariable=self.amd_balance_var, 
                             style='Modern.TEntry', width=25)
        amd_entry.pack(anchor=tk.W)
        
    def create_currency_section_modern(self, parent):
        """Современная секция выбора валюты"""
        section = tk.Frame(parent, bg=self.colors['card'])
        section.pack(fill=tk.X, pady=(0, 32))
        
        # Заголовок
        ttk.Label(section, text="Параметры расчета", style='Subheading.TLabel').pack(anchor=tk.W)
        ttk.Label(section, text="Выберите начальную валюту и сумму для расчета", 
                 style='Caption.TLabel').pack(anchor=tk.W, pady=(2, 16))
        
        # Выбор валюты
        currency_container = tk.Frame(section, bg=self.colors['card'])
        currency_container.pack(fill=tk.X, pady=(0, 16))
        
        ttk.Label(currency_container, text="Начальная валюта", 
                 style='Body.TLabel').pack(anchor=tk.W, pady=(0, 8))
        
        self.start_currency_var = tk.StringVar(value="RUB")
        
        radio_container = tk.Frame(currency_container, bg=self.colors['card'])
        radio_container.pack(anchor=tk.W)
        
        # Современные радиокнопки
        rub_radio = ttk.Radiobutton(radio_container, text="Рубли (RUB)", 
                                   variable=self.start_currency_var, value="RUB")
        rub_radio.pack(side=tk.LEFT, padx=(0, 24))
        
        amd_radio = ttk.Radiobutton(radio_container, text="Драмы (AMD)", 
                                   variable=self.start_currency_var, value="AMD")
        amd_radio.pack(side=tk.LEFT)
        
        # Сумма
        amount_container = tk.Frame(section, bg=self.colors['card'])
        amount_container.pack(fill=tk.X)
        
        ttk.Label(amount_container, text="Сумма для расчета", 
                 style='Body.TLabel').pack(anchor=tk.W, pady=(0, 4))
        
        self.start_amount_var = tk.StringVar(value="10,000")
        amount_entry = ttk.Entry(amount_container, textvariable=self.start_amount_var, 
                               style='Modern.TEntry', width=25)
        amount_entry.pack(anchor=tk.W)
        
    def create_rates_section_modern(self, parent):
        """Современная секция курсов"""
        section = tk.Frame(parent, bg=self.colors['card'])
        section.pack(fill=tk.X, pady=(0, 32))
        
        # Заголовок
        ttk.Label(section, text="Курсы обмена", style='Subheading.TLabel').pack(anchor=tk.W)
        ttk.Label(section, text="Актуальные курсы с бирж и обменников", 
                 style='Caption.TLabel').pack(anchor=tk.W, pady=(2, 16))
        
        self.rate_vars = {}
        
        # Сетка курсов 2x3
        rates_grid = tk.Frame(section, bg=self.colors['card'])
        rates_grid.pack(fill=tk.X)
        
        rates_data = [
            ("Покупка 1$ за рубли (Bybit)", "USD_RUB_BYBIT_BUY", "95.5"),
            ("Продажа 1$ за рубли (Bybit)", "USD_RUB_BYBIT_SELL", "96.0"),
            ("Покупка 1$ за драмы (Bybit)", "USD_AMD_BYBIT_BUY", "385"),
            ("Продажа 1$ за драмы (Bybit)", "USD_AMD_BYBIT_SELL", "387"),
            ("Покупка 1$ за рубли (Обменник)", "USD_RUB_EXCHANGER", "95.8"),
            ("Покупка драм за 1 рубль", "RUB_AMD_EXCHANGER", "4.03"),
        ]
        
        for i, (label, key, default) in enumerate(rates_data):
            row = i // 2
            col = i % 2
            
            rate_container = tk.Frame(rates_grid, bg=self.colors['card'])
            rate_container.grid(row=row, column=col, sticky='w', padx=(0, 24), pady=(0, 16))
            
            ttk.Label(rate_container, text=label, 
                     style='Body.TLabel').pack(anchor=tk.W, pady=(0, 4))
            
            self.rate_vars[key] = tk.StringVar(value=default)
            rate_entry = ttk.Entry(rate_container, textvariable=self.rate_vars[key], 
                                 style='Modern.TEntry', width=15)
            rate_entry.pack(anchor=tk.W)
            
    def create_commission_section_modern(self, parent):
        """Современная секция комиссий"""
        section = tk.Frame(parent, bg=self.colors['card'])
        section.pack(fill=tk.X, pady=(0, 32))
        
        # Заголовок
        ttk.Label(section, text="Комиссии (%)", style='Subheading.TLabel').pack(anchor=tk.W)
        ttk.Label(section, text="Процентные ставки платформ", 
                 style='Caption.TLabel').pack(anchor=tk.W, pady=(2, 16))
        
        self.commission_vars = {}
        
        # Сетка комиссий 2x2
        comm_grid = tk.Frame(section, bg=self.colors['card'])
        comm_grid.pack(fill=tk.X)
        
        commissions_data = [
            ("Bybit P2P", "BYBIT", "0.1"),
            ("Обменники", "EXCHANGER", "1.0"),
            ("Российская карта", "RU_CARD", "0.0"),
            ("Армянская карта", "AM_CARD", "0.0"),
        ]
        
        for i, (label, key, default) in enumerate(commissions_data):
            row = i // 2
            col = i % 2
            
            comm_container = tk.Frame(comm_grid, bg=self.colors['card'])
            comm_container.grid(row=row, column=col, sticky='w', padx=(0, 24), pady=(0, 12))
            
            ttk.Label(comm_container, text=label, 
                     style='Body.TLabel').pack(anchor=tk.W, pady=(0, 4))
            
            self.commission_vars[key] = tk.StringVar(value=default)
            comm_entry = ttk.Entry(comm_container, textvariable=self.commission_vars[key], 
                                 style='Modern.TEntry', width=12)
            comm_entry.pack(anchor=tk.W)
            
    def create_calculate_button_modern(self, parent):
        """Современная кнопка расчета"""
        button_container = tk.Frame(parent, bg=self.colors['card'])
        button_container.pack(fill=tk.X, pady=(16, 0))
        
        # Создаем кастомную кнопку
        self.calc_button = tk.Button(button_container,
                                   text="Рассчитать арбитраж",
                                   command=self.calculate_arbitrage,
                                   bg=self.colors['primary'],
                                   fg='white',
                                   font=('Inter', 12, 'bold'),
                                   relief='flat',
                                   bd=0,
                                   pady=16,
                                   cursor='hand2',
                                   activebackground='#1d4ed8',
                                   activeforeground='white')
        self.calc_button.pack(fill=tk.X)
        
        # Hover эффекты
        def on_enter(e):
            self.calc_button.config(bg='#1d4ed8')
        def on_leave(e):
            self.calc_button.config(bg=self.colors['primary'])
            
        self.calc_button.bind("<Enter>", on_enter)
        self.calc_button.bind("<Leave>", on_leave)
        
    def create_results_card(self, parent):
        """Создает карточку результатов"""
        # Правая колонка
        results_container = tk.Frame(parent, bg=self.colors['bg'])
        results_container.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Карточка результатов
        results_card = tk.Frame(results_container, 
                              bg=self.colors['card'],
                              relief='flat',
                              bd=0)
        results_card.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)
        
        # Тень
        shadow_frame = tk.Frame(results_container,
                              bg='#00000008',
                              relief='flat')
        shadow_frame.place(in_=results_card, x=4, y=4,
                          relwidth=1, relheight=1)
        results_card.lift()
        
        # Контент
        content = tk.Frame(results_card, bg=self.colors['card'])
        content.pack(fill=tk.BOTH, expand=True, padx=32, pady=32)
        
        # Заголовок
        ttk.Label(content, text="Результаты арбитража", 
                 style='Heading.TLabel').pack(anchor=tk.W, pady=(0, 8))
        ttk.Label(content, text="Маршруты отсортированы по выгоде", 
                 style='Caption.TLabel').pack(anchor=tk.W, pady=(0, 24))
        
        # Таблица
        self.create_modern_table(content)
        
    def create_modern_table(self, parent):
        """Создает современную таблицу"""
        table_container = tk.Frame(parent, bg=self.colors['card'])
        table_container.pack(fill=tk.BOTH, expand=True)
        
        # Стиль для Treeview
        style = ttk.Style()
        style.configure("Modern.Treeview",
                       background=self.colors['card'],
                       foreground=self.colors['text_primary'],
                       rowheight=40,
                       fieldbackground=self.colors['card'],
                       borderwidth=0,
                       relief='flat')
        style.configure("Modern.Treeview.Heading",
                       background=self.colors['bg'],
                       foreground=self.colors['text_secondary'],
                       font=('Inter', 10, 'bold'),
                       relief='flat',
                       borderwidth=0)
        
        columns = ("Маршрут", "Итоговая сумма", "Прибыль", "Процент", "Комиссия")
        self.results_tree = ttk.Treeview(table_container, 
                                        columns=columns, 
                                        show='headings',
                                        style="Modern.Treeview",
                                        height=20)
        
        # Настройка колонок
        column_widths = [300, 150, 120, 100, 120]
        for i, (col, width) in enumerate(zip(columns, column_widths)):
            self.results_tree.heading(col, text=col)
            self.results_tree.column(col, width=width, anchor='center' if i > 0 else 'w')
        
        # Скроллбары
        v_scrollbar = ttk.Scrollbar(table_container, orient=tk.VERTICAL, 
                                   command=self.results_tree.yview)
        self.results_tree.configure(yscrollcommand=v_scrollbar.set)
        
        self.results_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
    def calculate_arbitrage(self):
        """Выполняет расчет арбитража"""
        try:
            # Собираем данные
            settings = self.collect_settings()
            
            # Расчет
            calculator = SimpleArbitrageCalculator(settings)
            routes = calculator.calculate_routes()
            
            # Отображение
            self.display_results(routes)
            
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка при расчете:\n{str(e)}")
    
    def collect_settings(self) -> CalculationSettings:
        """Собирает настройки"""
        # Очистка от запятых в числах
        def clean_number(text):
            return float(text.replace(',', '').replace(' ', ''))
        
        # Баланс
        balance = Balance(
            rub_amount=clean_number(self.rub_balance_var.get()),
            amd_amount=clean_number(self.amd_balance_var.get())
        )
        
        # Валюта и сумма
        start_currency = Currency(self.start_currency_var.get())
        start_amount = clean_number(self.start_amount_var.get())
        
        # Курсы (используем ту же логику)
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
        # Очистка
        for item in self.results_tree.get_children():
            self.results_tree.delete(item)
        
        if not routes:
            self.results_tree.insert("", tk.END, values=(
                "Нет доступных маршрутов", "", "", "", ""
            ))
            return
            
        for i, route in enumerate(routes[:20]):
            # Описание маршрута
            route_desc = f"{route.start_currency.value} → {route.final_currency.value}"
            if len(route.steps) > 0:
                route_desc += " (многошаговый)"
            
            # Определение тега для цвета
            if route.profit_loss_percent > 0:
                tag = "profit"
            elif route.profit_loss_percent < 0:
                tag = "loss"
            else:
                tag = "neutral"
            
            self.results_tree.insert("", tk.END, values=(
                route_desc,
                f"{route.final_amount:,.2f} {route.final_currency.value}",
                f"{route.profit_loss:+,.2f}",
                f"{route.profit_loss_percent:+.2f}%",
                f"{route.total_commission:.2f}"
            ), tags=(tag,))
        
        # Современные цвета
        self.results_tree.tag_configure("profit", 
                                       background='#ecfdf5', 
                                       foreground='#065f46')
        self.results_tree.tag_configure("loss", 
                                       background='#fef2f2', 
                                       foreground='#991b1b')
        self.results_tree.tag_configure("neutral", 
                                       background=self.colors['card'], 
                                       foreground=self.colors['text_secondary'])
        
    def run(self):
        """Запускает приложение"""
        self.root.mainloop()


if __name__ == "__main__":
    app = ModernMinimalUI()
    app.run()
