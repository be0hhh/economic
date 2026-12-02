#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ЗАДАЧА 3. ЛИНЕЙНАЯ ПОЛЕЗНОСТЬ И УСЛОВИЯ КУНА — ТАККЕРА

Формулировка:
    U(x,y)=2x+y, x>=0, y>=0.
    Максимизировать полезность при бюджете Px*x+Py*y<=M.

В условии фотографии численные Px, Py и M не заданы.
Поэтому основной ответ — аналитические ветви, а не выдуманная числовая точка.

Что используется:
    - Лагранжиан;
    - условия KKT;
    - дополняющая нежёсткость;
    - сравнение MUx/Px и MUy/Py.

НАСТРОЙКИ — МЕНЯТЬ ТОЛЬКО ЭТОТ БЛОК:
"""

MODE = "branches"      # branches | solve
A = 2.0                # коэффициент x в U=a*x+b*y
B = 1.0                # коэффициент y в U=a*x+b*y
PX = None              # цена x; None -> цена не задана в условии
PY = None              # цена y; None -> цена не задана в условии
INCOME = None          # бюджет M; None -> бюджет не задан в условии

# Только для наглядного графика трёх ветвей, это НЕ данные контрольной:
DEMO_PY = 1.0
DEMO_INCOME = 12.0


from run import fmt, heading, step, require_positive, linear_utility_optimum


def run(plot: bool = False, mode: str | None = None):
    selected_mode = mode or MODE
    if selected_mode not in ("branches", "solve"):
        raise ValueError("task3: MODE должен быть branches или solve.")
    require_positive(A=A, B=B)

    heading("ЗАДАЧА 3. ЛИНЕЙНАЯ ПОЛЕЗНОСТЬ И КУНА — ТАККЕРА")
    print(f"U(x,y)={fmt(A)}x+{fmt(B)}y.")
    print("Бюджет: Px·x+Py·y≤M, x≥0, y≥0.")
    print("Численные цены и бюджет в исходном условии не указаны.")
    print("Поэтому сначала получаем общее решение через Px, Py и M.")

    step("1", "Записываем Лагранжиан")
    print("L = ax+by + λ(M−Px·x−Py·y) + μx·x + μy·y.")

    step("2", "Записываем условия KKT")
    print("Стационарность:")
    print("a−λPx+μx=0;  b−λPy+μy=0.")
    print("Допустимость множителей: λ≥0, μx≥0, μy≥0.")
    print("Допустимость набора: M−Px·x−Py·y≥0, x≥0, y≥0.")
    print("Дополняющая нежёсткость:")
    print("λ(M−Px·x−Py·y)=0;  μx·x=0;  μy·y=0.")
    print("Так как полезность возрастает по обоим благам, бюджет расходуется полностью.")

    step("3", "Сравниваем полезность на одну денежную единицу")
    print(f"Для x: MUx/Px = {fmt(A)}/Px.")
    print(f"Для y: MUy/Py = {fmt(B)}/Py.")
    threshold_text = f"Px* = (a/b)·Py = ({fmt(A)}/{fmt(B)})·Py."
    print(f"Граница ветвей: {threshold_text}")

    step("4", "Получаем три возможные ветви")
    print(f"Если Px < ({fmt(A)}/{fmt(B)})Py, то выгоднее только x:")
    print("  x*=M/Px, y*=0.")
    print(f"Если Px > ({fmt(A)}/{fmt(B)})Py, то выгоднее только y:")
    print("  x*=0, y*=M/Py.")
    print(f"Если Px = ({fmt(A)}/{fmt(B)})Py, то:")
    print("  любой набор на бюджетном отрезке Px·x+Py·y=M оптимален.")
    print("  В случае равенства вся бюджетная линия является множеством оптимумов.")

    if PX is not None and PY is not None:
        require_positive(PX=PX, PY=PY)
        threshold = A * PY / B
        print("\nПроверка с заданными ценами:")
        print(f"Px={fmt(PX)}, Py={fmt(PY)}, граница Px*={fmt(threshold)}.")
        if INCOME is not None:
            result = linear_utility_optimum(A, B, INCOME, PX, PY)
            print(f"M={fmt(INCOME)}.")
            if result["case"] == "only_x":
                print(f"Оптимум: x*=M/Px={fmt(result['x'])}, y*=0.")
                print(f"Umax={fmt(result['utility'])}.")
            elif result["case"] == "only_y":
                print(f"Оптимум: x*=0, y*=M/Py={fmt(result['y'])}.")
                print(f"Umax={fmt(result['utility'])}.")
            else:
                print("Px/Py совпадает с a/b: оптимален весь бюджетный отрезок.")
                print(f"Его концы: (0; {fmt(INCOME/PY)}) и ({fmt(INCOME/PX)}; 0).")
        else:
            print("M не задан: количественный спрос остаётся в виде M/Px или M/Py.")
    else:
        print("\nPX или PY не заданы: численно выбрать одну ветвь невозможно.")
        print("Калькулятор оставляет правильный кусочный ответ.")

    if plot:
        import matplotlib.pyplot as plt
        py = PY if PY is not None else DEMO_PY
        income = INCOME if INCOME is not None else DEMO_INCOME
        threshold = A * py / B
        prices = (threshold * 0.5, threshold, threshold * 1.5)
        titles = ("Px < (a/b)Py: только x",
                  "Px = (a/b)Py: весь отрезок",
                  "Px > (a/b)Py: только y")
        fig, axes = plt.subplots(1, 3, figsize=(12, 4.3), sharey=True)
        for ax, px, title in zip(axes, prices, titles):
            x_end, y_end = income / px, income / py
            result = linear_utility_optimum(A, B, income, px, py)
            if result["case"] == "only_x":
                u = A * x_end
            elif result["case"] == "only_y":
                u = B * y_end
            else:
                u = A * x_end
            ax.fill([0, x_end, 0], [0, 0, y_end], color="0.9", zorder=0)
            ax.plot([0, x_end], [y_end, 0], color="black", lw=2, label="Бюджет")
            ax.plot([0, u/A], [u/B, 0], color="0.35", ls="--", lw=1.5, label="Кривая безразличия")
            if result["case"] == "only_x":
                ax.scatter([x_end], [0], color="black", s=45, zorder=4)
            elif result["case"] == "only_y":
                ax.scatter([0], [y_end], color="black", s=45, zorder=4)
            else:
                ax.plot([0, x_end], [y_end, 0], color="black", lw=5, alpha=0.35)
            ax.set_title(title, fontsize=9)
            ax.set_xlabel("x")
            ax.grid(True, alpha=0.2)
            ax.set_xlim(0, max(x_end, income/threshold)*1.15)
        axes[0].set_ylabel("y")
        axes[1].legend(frameon=False, fontsize=8)
        fig.suptitle(
            f"Иллюстрация ветвей; условные M={fmt(income)}, Py={fmt(py)} "
            "(не исходные данные задания)"
        )
        fig.tight_layout()
        return fig
    return None


if __name__ == "__main__":
    run()
