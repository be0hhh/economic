#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ЗАДАЧА 4. МЕЖВРЕМЕННОЙ ВЫБОР И СБЕРЕЖЕНИЯ

Формулировка:
    U(C0,C1)=C0^0.5*C1^0.5,
    I0=400, I1=100, i=10%.

Нужно найти:
    - оптимальное потребление сейчас C0;
    - оптимальное потребление в будущем C1;
    - сбережения S0=I0-C0;
    - кредитор индивид или заёмщик.

Главные формулы:
    C1=I1+(1+i)(I0-C0).
    MU_C0/MU_C1 = (a/b)*(C1/C0) = 1+i.
    W=I0+I1/(1+i).
    C0*=a/(a+b)*W.
    C1*=b/(a+b)*(1+i)*W.

НАСТРОЙКИ — МЕНЯТЬ ТОЛЬКО ЭТОТ БЛОК:
"""

MODE = "optimum"       # optimum | given_c0 | given_c1 | solve_rate | zero_savings_rate
A = 0.5                # показатель текущего потребления
B = 0.5                # показатель будущего потребления
INCOME_NOW = 400.0     # I0
INCOME_LATER = 100.0   # I1
RATE = 0.10            # i=0.10 означает 10%

# Дополнительные данные для альтернативных режимов:
C0_GIVEN = 245.4545454545  # пример из оптимума этого варианта; замени при другом условии
C1_GIVEN = 270.0            # пример из оптимума этого варианта; замени при другом условии


from run import fmt, heading, step, require_positive, require_nonnegative, intertemporal_optimum, close


def run(plot: bool = False, mode: str | None = None):
    selected_mode = mode or MODE
    allowed = ("optimum", "given_c0", "given_c1", "solve_rate", "zero_savings_rate")
    if selected_mode not in allowed:
        raise ValueError(f"task4: MODE должен быть одним из {allowed}.")

    require_positive(A=A, B=B, INCOME_NOW=INCOME_NOW)
    require_nonnegative(INCOME_LATER=INCOME_LATER)
    if RATE <= -1:
        raise ValueError("RATE должен быть больше -1.")

    heading("ЗАДАЧА 4. МЕЖВРЕМЕННОЙ ВЫБОР")
    print(f"U=C0^{fmt(A)}·C1^{fmt(B)}, I0={fmt(INCOME_NOW)}, "
          f"I1={fmt(INCOME_LATER)}, i={fmt(RATE*100)}%.")

    step("1", "Записываем межвременное бюджетное ограничение")
    print("C1 = I1 + (1+i)(I0−C0).")
    print("Сбережения S0=I0−C0 переходят в будущее с процентом (1+i).")

    step("2", "Выводим условие оптимума")
    print("MU_C0/MU_C1 = (a/b)·(C1/C0) = 1+i.")
    print("Следовательно, C1 = [(b/a)(1+i)]·C0.")

    if selected_mode == "zero_savings_rate":
        step("3", "Находим ставку, при которой сбережения равны нулю")
        require_positive(INCOME_LATER=INCOME_LATER)
        zero_rate = A * INCOME_LATER / (B * INCOME_NOW) - 1
        print("При S0=0 имеем C0=I0.")
        print("Из оптимального условия и бюджета:")
        print("i_zero = a·I1/(b·I0) − 1.")
        print(f"i_zero = {fmt(zero_rate*100)}%.")
        return None

    if selected_mode == "given_c0":
        require_nonnegative(C0_GIVEN=C0_GIVEN)
        gross = 1 + RATE
        c1 = INCOME_LATER + gross * (INCOME_NOW - C0_GIVEN)
        savings = INCOME_NOW - C0_GIVEN
        print("\nЗадан C0, вычисляем C1 по бюджету:")
        print(f"C1={fmt(INCOME_LATER)}+{fmt(gross)}·({fmt(INCOME_NOW)}−{fmt(C0_GIVEN)})"
              f"={fmt(c1)}.")
        print(f"S0=I0−C0={fmt(savings)}.")
        print("Это бюджетный расчёт; заданное C0 не обязательно является оптимальным.")
        return None

    if selected_mode == "given_c1":
        require_nonnegative(C1_GIVEN=C1_GIVEN)
        gross = 1 + RATE
        c0 = INCOME_NOW - (C1_GIVEN - INCOME_LATER) / gross
        savings = INCOME_NOW - c0
        print("\nЗадан C1, восстанавливаем C0 из бюджетного ограничения:")
        print(f"C0=I0−(C1−I1)/(1+i)={fmt(c0)}.")
        print(f"S0=I0−C0={fmt(savings)}.")
        return None

    if selected_mode == "solve_rate":
        require_nonnegative(C0_GIVEN=C0_GIVEN, C1_GIVEN=C1_GIVEN)
        denominator = INCOME_NOW - C0_GIVEN
        if close(denominator, 0):
            raise ValueError("При C0=I0 нельзя определить ставку из этой формы бюджета.")
        solved_rate = (C1_GIVEN - INCOME_LATER) / denominator - 1
        print("\nЗаданы C0 и C1, восстанавливаем ставку:")
        print("i=(C1−I1)/(I0−C0)−1.")
        print(f"i={fmt(solved_rate*100)}%.")
        return None

    step("3", "Приводим бюджет к текущей стоимости")
    result = intertemporal_optimum(A, B, INCOME_NOW, INCOME_LATER, RATE)
    print("W = I0 + I1/(1+i).")
    print(f"W={fmt(INCOME_NOW)}+{fmt(INCOME_LATER)}/{fmt(result['gross_rate'])}"
          f"={fmt(result['wealth'])}.")
    print(f"C0*=[a/(a+b)]W={fmt(result['c0'])}.")
    print(f"C1*=[b/(a+b)](1+i)W={fmt(result['c1'])}.")

    step("4", "Находим сбережения и экономический смысл")
    savings = result["savings"]
    print(f"S0=I0−C0={fmt(INCOME_NOW)}−{fmt(result['c0'])}={fmt(savings)}.")
    if savings > 0 and not close(savings, 0):
        print("S0>0: индивид сберегает, то есть является кредитором.")
    elif savings < 0 and not close(savings, 0):
        print("S0<0: индивид занимает средства, то есть является заёмщиком.")
    else:
        print("S0=0: потребление в текущем периоде равно текущему доходу.")

    print("\nПроверка условия касания:")
    lhs = (A / B) * result["c1"] / result["c0"]
    print(f"(a/b)·(C1/C0)={fmt(lhs)}; 1+i={fmt(result['gross_rate'])}.")

    if plot:
        import matplotlib.pyplot as plt
        wealth = result["wealth"]
        gross = result["gross_rate"]
        c0, c1 = result["c0"], result["c1"]
        xmax, ymax = wealth * 1.12, wealth * gross * 1.12
        fig, ax = plt.subplots(figsize=(7.5, 5.2))
        ax.plot([0, wealth], [gross*wealth, 0], color="black", lw=2,
                label="Межвременной бюджет")
        xs_start = max(c0 * 0.3, xmax/500)
        xs = [xs_start + (xmax-xs_start)*i/400 for i in range(401)]
        utility = c0**A * c1**B
        ys = [(utility / x**A)**(1/B) for x in xs]
        ax.plot(xs, ys, color="0.35", ls="--", lw=1.6, label="Кривая безразличия")
        ax.scatter([c0], [c1], color="black", s=55, zorder=5, label="Оптимум")
        ax.scatter([INCOME_NOW], [INCOME_LATER], color="0.45", marker="s",
                   s=50, zorder=5, label="Точка доходов")
        ax.annotate(f"Оптимум ({fmt(c0)}; {fmt(c1)})", (c0, c1),
                    xytext=(7, 7), textcoords="offset points")
        ax.annotate("Доходы", (INCOME_NOW, INCOME_LATER),
                    xytext=(7, 7), textcoords="offset points")
        ax.set(xlim=(0, xmax), ylim=(0, ymax),
               xlabel="Текущее потребление C0",
               ylabel="Будущее потребление C1",
               title="Межвременной выбор")
        ax.grid(True, alpha=0.25)
        ax.legend(frameon=False, fontsize=8)
        return fig
    return None


if __name__ == "__main__":
    run()
