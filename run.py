#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
МАТЕМАТИЧЕСКАЯ ЭКОНОМИКА — ОБЩИЙ МОДУЛЬ И ЗАПУСКАТОР

Запуск:
    python run.py 1
    python run.py 2
    python run.py 3
    python run.py 4
    python run.py 5
    python run.py all

Необязательные параметры:
    python run.py 2 --mode marshall
    python run.py 2 --plot
    python run.py all --plot

В проекте ровно шесть файлов:
    run.py, task1.py, task2.py, task3.py, task4.py, task5.py

run.py содержит общие математические функции и запускает выбранную задачу.
Параметры каждой задачи редактируются в CONFIG в начале соответствующего taskN.py.

По умолчанию расчёты используют только стандартную библиотеку Python.
SymPy нужен только для символьных вспомогательных функций ниже.
Matplotlib нужен только для построения графиков по флагу --plot.
"""

from __future__ import annotations

import argparse
import importlib
import math
import sys
from typing import Any


# ---------------------------------------------------------------------------
# 1. ОБЩИЕ ФУНКЦИИ ВЫВОДА
# ---------------------------------------------------------------------------

def fmt(value: Any, digits: int = 4) -> str:
    """Красивый вывод чисел с десятичной запятой."""
    if value is None:
        return "не задано"
    if isinstance(value, bool):
        return str(value)
    if isinstance(value, (int, float)):
        if not math.isfinite(float(value)):
            return str(value)
        if abs(float(value) - round(float(value))) < 10 ** (-digits):
            return str(int(round(float(value))))
        return f"{float(value):.{digits}f}".rstrip("0").rstrip(".").replace(".", ",")
    return str(value)


def heading(title: str) -> None:
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


def step(number: str, title: str) -> None:
    print(f"\n{number}. {title}")


def require_positive(**values: float) -> None:
    """Проверка строго положительных параметров."""
    for name, value in values.items():
        if value is None:
            raise ValueError(f"Не задан параметр {name}. Заполни его в CONFIG задачи.")
        if value <= 0:
            raise ValueError(f"Параметр {name} должен быть положительным, получено {value}.")


def require_nonnegative(**values: float) -> None:
    """Проверка неотрицательных параметров."""
    for name, value in values.items():
        if value is None:
            raise ValueError(f"Не задан параметр {name}. Заполни его в CONFIG задачи.")
        if value < 0:
            raise ValueError(f"Параметр {name} не может быть отрицательным, получено {value}.")


def close(a: float, b: float, tol: float = 1e-9) -> bool:
    return math.isclose(float(a), float(b), rel_tol=tol, abs_tol=tol)


# ---------------------------------------------------------------------------
# 2. ОБЩИЕ ЧИСЛОВЫЕ ФУНКЦИИ ДЛЯ ЭКОНОМИЧЕСКИХ ЗАДАЧ
# ---------------------------------------------------------------------------

def cobb_douglas_marshall(a: float, b: float, income: float,
                          px: float, py: float) -> tuple[float, float]:
    """
    Спрос Маршалла для U=x^a*y^b:
        x*=a/(a+b)*I/Px
        y*=b/(a+b)*I/Py
    """
    require_positive(a=a, b=b, income=income, px=px, py=py)
    total = a + b
    return a / total * income / px, b / total * income / py


def cobb_douglas_hicks(a: float, b: float, utility: float,
                       px: float, py: float) -> tuple[float, float, float]:
    """
    Спрос Хикса: минимизирует расходы при фиксированной полезности U.

    Из условия касания:
        y/x = (b/a)*(Px/Py) = k
        x^a*(kx)^b = U

    Возвращает xH, yH и минимальные расходы e(P,U).
    """
    require_positive(a=a, b=b, utility=utility, px=px, py=py)
    k = (b / a) * (px / py)
    xh = (utility / (k ** b)) ** (1 / (a + b))
    yh = k * xh
    expenditure = px * xh + py * yh
    return xh, yh, expenditure


def elasticity_from_demand(demand: float, derivative: float,
                           variable: float) -> float:
    """Точечная эластичность: (dQ/dz)*(z/Q)."""
    require_positive(demand=demand, variable=variable)
    return derivative * variable / demand


def linear_utility_optimum(a: float, b: float, income: float,
                           px: float, py: float) -> dict[str, Any]:
    """
    Максимизация U=a*x+b*y при Px*x+Py*y<=I, x,y>=0.

    Сравниваем MUx/Px=a/Px и MUy/Py=b/Py.
    """
    require_positive(a=a, b=b, income=income, px=px, py=py)
    score_x, score_y = a / px, b / py
    if close(score_x, score_y):
        return {
            "case": "continuum",
            "x": None,
            "y": None,
            "threshold_px": a * py / b,
            "utility": a * income / px,
        }
    if score_x > score_y:
        return {
            "case": "only_x",
            "x": income / px,
            "y": 0.0,
            "threshold_px": a * py / b,
            "utility": a * income / px,
        }
    return {
        "case": "only_y",
        "x": 0.0,
        "y": income / py,
        "threshold_px": a * py / b,
        "utility": b * income / py,
    }


def intertemporal_optimum(a: float, b: float, income_now: float,
                          income_later: float, rate: float) -> dict[str, float]:
    """
    Максимум U=C0^a*C1^b при двухпериодном бюджетном ограничении.

    W = I0 + I1/(1+i)
    C0 = a/(a+b)*W
    C1 = b/(a+b)*(1+i)*W
    S0 = I0-C0
    """
    require_positive(a=a, b=b, income_now=income_now)
    require_nonnegative(income_later=income_later)
    if rate <= -1:
        raise ValueError("Ставка i должна быть больше -1.")
    gross_rate = 1 + rate
    wealth = income_now + income_later / gross_rate
    c0 = a / (a + b) * wealth
    c1 = b / (a + b) * gross_rate * wealth
    return {
        "wealth": wealth,
        "gross_rate": gross_rate,
        "c0": c0,
        "c1": c1,
        "savings": income_now - c0,
    }


def quadratic_firm(fixed: float, linear: float, quadratic: float,
                   price: float) -> dict[str, float]:
    """
    Фирма: TC=F+cQ+dQ^2, d>0, цена P задана.

    Q*=max(0,(P-c)/(2d)); TR=PQ; VC=cQ+dQ^2;
    profit=TR-(F+VC); PS=TR-VC.
    """
    require_nonnegative(fixed=fixed, linear=linear)
    require_positive(quadratic=quadratic)
    require_nonnegative(price=price)
    q = max(0.0, (price - linear) / (2 * quadratic))
    tr = price * q
    vc = linear * q + quadratic * q * q
    tc = fixed + vc
    mc = linear + 2 * quadratic * q
    atc = tc / q if q > 0 else math.inf
    avc = vc / q if q > 0 else linear
    return {
        "q": q, "tr": tr, "vc": vc, "tc": tc,
        "profit": tr - tc, "producer_surplus": tr - vc,
        "mc": mc, "atc": atc, "avc": avc,
    }


# ---------------------------------------------------------------------------
# 3. СИМВОЛЬНАЯ МАТЕМАТИКА (SYMPY — НЕ НУЖЕН ДЛЯ ОБЫЧНОГО ЗАПУСКА)
# ---------------------------------------------------------------------------

sp = None


def _need_sympy() -> None:
    """Загружает SymPy только при вызове символьной функции."""
    global sp
    if sp is None:
        try:
            import sympy as sympy_module
        except ImportError as error:
            raise RuntimeError(
                "Для символьных функций нужен SymPy. Установи его командой: "
                "python -m pip install sympy"
            ) from error
        sp = sympy_module


def sym(names: str, nn: bool = False, real: bool = False):
    """Создать символы: >0 по умолчанию; nn=True -> >=0; real=True -> вещественные."""
    _need_sympy()
    if real:
        return sp.symbols(names, real=True)
    return sp.symbols(names, nonnegative=True) if nn else sp.symbols(names, positive=True)


def eq(left, right=0):
    """Создать точное уравнение left=right; например 0.25 преобразуется в 1/4."""
    _need_sympy()
    return sp.Eq(sp.nsimplify(left, rational=True), sp.nsimplify(right, rational=True))


def d(expression, variable):
    """Частная производная."""
    _need_sympy()
    return sp.simplify(sp.diff(sp.nsimplify(expression, rational=True), variable))


def mrs(utility, x, y):
    """Положительная MRS=MUx/MUy; наклон кривой безразличия равен -MRS."""
    return sp.simplify(d(utility, x) / d(utility, y))


def at(obj, *dicts, **values):
    """Подстановка чисел в выражение или словарь по именам символов."""
    _need_sympy()
    raw = {key: value for mapping in dicts for key, value in mapping.items()}
    raw.update(values)
    by_name = {
        key.name if isinstance(key, sp.Symbol) else str(key): value
        for key, value in raw.items()
    }
    if isinstance(obj, dict):
        return {key: at(value, *dicts, **values) for key, value in obj.items()}
    expression = sp.sympify(obj)
    substitutions = {
        symbol: by_name[symbol.name]
        for symbol in expression.free_symbols
        if symbol.name in by_name
    }
    result = sp.simplify(expression.subs(substitutions))
    return float(result) if result.is_number and result.is_finite else result


def solve_sys(equations, variables, *dicts, **values):
    """Решить систему уравнений; возвращает dict или None."""
    _need_sympy()
    variables = (variables,) if isinstance(variables, sp.Symbol) else tuple(variables)
    prepared = [at(item, *dicts, **values) for item in equations] if (dicts or values) else list(equations)
    try:
        solutions = sp.solve(prepared, variables, dict=True)
    except (NotImplementedError, ValueError):
        solutions = []
    solutions = [
        {key: sp.simplify(value) for key, value in solution.items()}
        for solution in solutions
        if all(value.is_real is not False and not value.has(sp.I) for value in solution.values())
    ]
    if not solutions:
        return None
    positive = [
        solution for solution in solutions
        if all(value.is_positive is True for value in solution.values())
    ]
    chosen = positive[0] if len(positive) == 1 else solutions[0]
    return {
        key: float(value) if value.is_number and value.is_finite else value
        for key, value in chosen.items()
    }


def solve_kkt(system, variables, *dicts, **values):
    """
    Решить переданную систему KKT и проверить записанные неравенства.
    Сами условия KKT нужно сформулировать в задаче явно.
    """
    _need_sympy()
    ineq_types = (sp.Lt, sp.Le, sp.Gt, sp.Ge)
    variables = (variables,) if isinstance(variables, sp.Symbol) else tuple(variables)
    prepared = [
        at(item, *dicts, **values)
        for item in system if item not in (True, sp.true)
    ] if (dicts or values) else [
        item for item in system if item not in (True, sp.true)
    ]
    equations = [item for item in prepared if not isinstance(item, ineq_types)]
    inequalities = [item for item in prepared if isinstance(item, ineq_types)]
    try:
        solutions = sp.solve(equations, variables, dict=True)
    except (NotImplementedError, ValueError):
        solutions = []

    results = []
    for solution in solutions:
        conditions = []
        feasible = True
        for inequality in inequalities:
            check = sp.simplify(inequality.subs(solution))
            if check is sp.false or check.has(sp.zoo, sp.nan):
                feasible = False
                break
            if check is not sp.true:
                conditions.append(check)
        if feasible:
            results.append((solution, conditions))
    return results


def elast(expression, variable, *dicts, **values):
    """Символьная точечная эластичность (df/dz)*z/f."""
    _need_sympy()
    result = sp.simplify(sp.diff(expression, variable) * variable / expression)
    return at(result, *dicts, **values) if (dicts or values) else result


# ---------------------------------------------------------------------------
# 4. ЗАПУСК ЗАДАЧ
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="Калькулятор пяти задач по математической экономике."
    )
    parser.add_argument(
        "task",
        choices=("1", "2", "3", "4", "5", "all"),
        help="номер задачи или all",
    )
    parser.add_argument(
        "--mode",
        default=None,
        help="дополнительный режим выбранной задачи; варианты указаны в начале taskN.py",
    )
    parser.add_argument(
        "--plot",
        action="store_true",
        help="построить график после расчёта",
    )
    args = parser.parse_args(argv)

    if args.task == "all" and args.mode is not None:
        parser.error("--mode можно использовать только с одной задачей, не с all.")

    numbers = ("1", "2", "3", "4", "5") if args.task == "all" else (args.task,)
    figures = []

    for number in numbers:
        module = importlib.import_module(f"task{number}")
        figure = module.run(plot=args.plot, mode=args.mode)
        if figure is not None:
            figures.append(figure)

    if figures:
        try:
            import matplotlib.pyplot as plt
        except ImportError as error:
            raise RuntimeError(
                "Для графиков нужен Matplotlib: python -m pip install matplotlib"
            ) from error
        plt.show()


if __name__ == "__main__":
    # Нужен для того, чтобы taskN.py импортировали именно этот экземпляр run.py,
    # а не загружали его второй раз под другим именем.
    sys.modules.setdefault("run", sys.modules[__name__])
    main()
