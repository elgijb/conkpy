# 🔢 Equation Analyzer & Visualizer

Программа на Python, которая:
- решает уравнения любой степени;
- упрощает и раскрывает выражения;
- строит график функции и отмечает найденные корни.

---

## 🚀 Установка

1. Клонируй проект или скачай файлы:
   ```bash
   git clone https://github.com/yourusername/conkpy.git
   cd conkpy


2. Создай виртуальное окружение:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Установи зависимости:

   ```bash
   pip install sympy matplotlib numpy
   ```

---

## 🧮 Использование

Запусти основной файл:

```bash
python main.py
```

Пример вызова функции:

```python
from main import solve_analyze_plot

solve_analyze_plot("x**2 - 5*x + 6 = 0")
```

**Результат:**

* В консоли: раскрытые скобки, упрощённое выражение, факторизация и корни.
* На экране: график функции с отмеченными корнями.

---

## 🧠 Примеры

**Линейное уравнение**

```python
solve_analyze_plot("3*x + 4 = 10")
```

**Квадратное уравнение**

```python
solve_analyze_plot("x**2 - 5*x + 6 = 0")
```

**Сложное выражение**

```python
solve_analyze_plot("(x - 2)*(x - 3) = x + 1")
```

---

## 📦 Зависимости

* [SymPy](https://www.sympy.org) — решение и упрощение уравнений
* [NumPy](https://numpy.org) — вычисления и массивы
* [Matplotlib](https://matplotlib.org) — визуализация графиков


