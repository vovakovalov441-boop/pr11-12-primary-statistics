# ПР 11-12. Первинна обробка статистичних даних програмних систем

Ковальов Володимир, група ЗІПЗ-25-1. Варіант 13: Блок 2 — варіант 2 (використання RAM сервером), Блок 4 — варіант 4 (час реакції UI).

## Що робить програма
| Блок | Файл | Зміст |
|---|---|---|
| 1 | `PythonApplication1.py` | Вибірка n = 20: варіаційний ряд, статистичний розподіл, x̄, s², S², S, x̃, Mₒ, R, V, ECDF |
| 2 | `block2_variants.py` | N(1024, 128²), n = 200, seed 42: інтервальний ряд за Стерджесом (k = 8), гістограма + полігон, згруповані оцінки |
| 3 | `PythonApplication1.py` | +10 аномалій, Boxplot, фільтрація за 1,5·IQR, порівняння x̄ і x̃ |
| 4 | `PythonApplication1.py` | Час реакції UI, n = 150: Q₁, Q₂, Q₃, Boxplot, частка затримок > 100 мс |

## Запуск
```
pip install -r requirements.txt
cd PythonApplication1
python PythonApplication1.py
```
Результати виводяться в консоль, графіки зберігаються в `PythonApplication1/graphics/`.

## Структура
```
├── PythonApplication1.sln
├── PythonApplication1/
│   ├── PythonApplication1.py
│   ├── block2_variants.py
│   └── graphics/
├── report/
│   └── PR11-12_Report_Kovalov_Volodymyr.pdf
├── README.md
├── requirements.txt
└── .gitignore
```
