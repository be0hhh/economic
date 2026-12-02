#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ЗАДАЧА 1. ФУНКЦИЯ ПОЛЕЗНОСТИ И КРИВАЯ БЕЗРАЗЛИЧИЯ

Формулировка:
    U(x,y) = x^alpha + y^beta,
    0 < alpha < 1, 0 < beta < 1, x>0, y>0.

Нужно:
    1) выразить кривую безразличия y как функцию x;
    2) показать отрицательный наклон;
    3) доказать строгую монотонность;
    4) доказать строгую выпуклость предпочтений.

Что используется:
    - фиксация уровня полезности Ubar;
    - неявное дифференцирование;
    - знаки первых и вторых производных;
    - Гессиан функции полезности.

НАСТРОЙКИ — МЕНЯТЬ ТОЛЬКО ЭТОТ БЛОК:
"""

MODE = "general"       # general | level_from_bundle
ALPHA = 0.5            # показатель x
BETA = 0.5             # показатель y
LEVEL_U = 2.0          # только числовая иллюстрация; None -> оставить символ Ubar

# Используется только при MODE="level_from_bundle":
X_GIVEN = 1.0
Y_GIVEN = 1.0


from run import fmt, heading, step, require_positive, close


def run(plot: bool = False, mode: str | None = None):
    selected_mode = mode or MODE
    if selected_mode not in ("general", "level_from_bundle"):
        raise ValueError("task1: MODE должен быть general или level_from_bundle.")

    require_positive(ALPHA=ALPHA, BETA=BETA)
    if not (0 < ALPHA < 1 and 0 < BETA < 1):
        raise ValueError("Для этой задачи требуется 0<ALPHA<1 и 0<BETA<1.")

    level = LEVEL_U
    if selected_mode == "level_from_bundle":
        require_positive(X_GIVEN=X_GIVEN, Y_GIVEN=Y_GIVEN)
        level = X_GIVEN ** ALPHA + Y_GIVEN ** BETA

    heading("ЗАДАЧА 1. КРИВАЯ БЕЗРАЗЛИЧИЯ")
    print("Дано: U(x,y)=x^α+y^β, 0<α<1, 0<β<1, x>0, y>0.")
    print(f"В калькуляторе: α={fmt(ALPHA)}, β={fmt(BETA)}.")
    if selected_mode == "level_from_bundle":
        print(
            f"Уровень полезности найден по набору "
            f"(x,y)=({fmt(X_GIVEN)}; {fmt(Y_GIVEN)}): Ubar={fmt(level)}."
        )

    step("1", "Фиксируем уровень полезности")
    print("x^α + y^β = Ubar = const.")
    print("Выражаем y:")
    print("y(x) = (Ubar − x^α)^(1/β).")
    print("Область: 0 < x < Ubar^(1/α).")

    step("2", "Находим первую производную")
    print("Дифференцируем равенство x^α+y^β=Ubar:")
    print("α·x^(α−1) + β·y^(β−1)·y' = 0.")
    print("Отсюда:")
    print("y' = −α·x^(α−1) / [β·y^(β−1)] < 0.")
    print("Вывод: кривая безразличия убывает.")

    step("3", "Находим вторую производную")
    print("Так как Uxy=0, ещё одно дифференцирование даёт:")
    print(
        "y'' = −[α(α−1)x^(α−2) + β(β−1)y^(β−2)(y')²]"
        " / [β·y^(β−1)] > 0."
    )
    print("Почему знак положительный:")
    print("  α−1<0 и β−1<0; оба слагаемых в числителе отрицательны.")
    print("  Знаменатель положителен, перед дробью стоит минус.")
    print("Вывод: кривая выпукла к началу координат.")

    step("4", "Доказываем монотонность предпочтений")
    print("Ux = α·x^(α−1) > 0.")
    print("Uy = β·y^(β−1) > 0.")
    print("Обе предельные полезности положительны.")
    print("Вывод: предпочтения строго монотонны.")

    step("5", "Доказываем выпуклость предпочтений")
    print("Uxx = α(α−1)x^(α−2) < 0.")
    print("Uyy = β(β−1)y^(β−2) < 0.")
    print("Uxy = 0.")
    print("Гессиан диагонален и отрицательно определён.")
    print("Следовательно, U строго вогнута.")
    print("Строгая вогнутость влечёт строгую квазивогнутость.")
    print("Итог: предпочтения строго выпуклы.")

    if level is not None:
        print(f"\nЧисловая кривая для Ubar={fmt(level)}:")
        print(f"y(x)=({fmt(level)}−x^{fmt(ALPHA)})^(1/{fmt(BETA)}).")
        print(f"Пересечения с осями: x={fmt(level ** (1/ALPHA))}, "
              f"y={fmt(level ** (1/BETA))}.")
    else:
        print("\nLEVEL_U=None: оставлена общая формула с параметром Ubar.")

    if plot:
        if level is None:
            print("График не построен: задай LEVEL_U в начале task1.py.")
            return None
        import matplotlib.pyplot as plt
        xmax = level ** (1 / ALPHA)
        ymax = level ** (1 / BETA)
        eps = xmax * 1e-5
        xs = [eps + (xmax - 2 * eps) * i / 400 for i in range(401)]
        ys = [(level - x ** ALPHA) ** (1 / BETA) for x in xs]
        fig, ax = plt.subplots(figsize=(7, 5))
        ax.plot(xs, ys, color="black", linewidth=2,
                label=f"Ubar={fmt(level)}, α={fmt(ALPHA)}, β={fmt(BETA)}")
        ax.scatter([0, xmax], [ymax, 0], color="black", facecolors="white", zorder=4)
        ax.set(xlim=(0, xmax * 1.08), ylim=(0, ymax * 1.08),
               xlabel="x", ylabel="y", title="Кривая безразличия")
        ax.grid(True, alpha=0.25)
        ax.legend(frameon=False)
        return fig
    return None


if __name__ == "__main__":
    run()
