#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ЗАДАЧА 5. МАКСИМИЗАЦИЯ ПРИБЫЛИ И ИЗЛИШЕК ПРОИЗВОДИТЕЛЯ

Формулировка варианта:
    TC(Q)=18+4Q+Q^2, цена P=16.
    Фирма может продать любое количество продукции по этой цене.

Нужно:
    - найти выпуск Q*, максимизирующий прибыль;
    - найти максимальную прибыль;
    - найти излишек производителя.

Общие формулы для TC=F+cQ+dQ^2:
    VC=cQ+dQ^2.
    MC=c+2dQ.
    π(Q)=PQ−TC(Q).
    P=MC(Q*) при положительном выпуске.
    PS=TR−VC — площадь между P и MC от 0 до Q*.

НАСТРОЙКИ — МЕНЯТЬ ТОЛЬКО ЭТОТ БЛОК:
"""

MODE = "optimum"       # optimum | given_q | supply | break_even
FIXED = 18.0           # постоянные издержки F
LINEAR = 4.0           # коэффициент c при Q
QUADRATIC = 1.0        # коэффициент d при Q^2; должен быть >0
PRICE = 16.0           # цена P; для режима supply можно поставить None
Q_GIVEN = 6.0          # пример: оптимальный выпуск этого варианта; замени при другом условии


import math
from run import fmt, heading, step, require_nonnegative, require_positive, quadratic_firm


def run(plot: bool = False, mode: str | None = None):
    selected_mode = mode or MODE
    allowed = ("optimum", "given_q", "supply", "break_even")
    if selected_mode not in allowed:
        raise ValueError(f"task5: MODE должен быть одним из {allowed}.")

    require_nonnegative(FIXED=FIXED, LINEAR=LINEAR)
    require_positive(QUADRATIC=QUADRATIC)

    heading("ЗАДАЧА 5. ПРИБЫЛЬ ФИРМЫ И ИЗЛИШЕК ПРОИЗВОДИТЕЛЯ")
    print(f"TC(Q)={fmt(FIXED)}+{fmt(LINEAR)}Q+{fmt(QUADRATIC)}Q².")
    print("VC(Q)=cQ+dQ²; MC(Q)=c+2dQ.")

    if selected_mode == "supply":
        step("1", "Получаем функцию предложения фирмы")
        print("При положительном выпуске P=MC=c+2dQ.")
        print("Отсюда Qs(P)=max(0,(P−c)/(2d)).")
        print(f"Qs(P)=max(0,(P−{fmt(LINEAR)})/(2·{fmt(QUADRATIC)})).")
        print(f"Цена остановки производства: P_shutdown=min AVC={fmt(LINEAR)}.")
        if PRICE is not None:
            result = quadratic_firm(FIXED, LINEAR, QUADRATIC, PRICE)
            print(f"При P={fmt(PRICE)} выпуск Qs={fmt(result['q'])}.")
        return None

    if selected_mode == "break_even":
        step("1", "Находим цену безубыточности")
        print("При P>c максимальная переменная часть прибыли равна (P−c)²/(4d).")
        print("Нулевая экономическая прибыль: (P−c)²/(4d)−F=0.")
        break_even = LINEAR + 2 * math.sqrt(QUADRATIC * FIXED)
        print(f"P_BE=c+2√(dF)={fmt(break_even)}.")
        print(f"Цена остановки производства: P_shutdown=c={fmt(LINEAR)}.")
        return None

    if selected_mode == "given_q":
        require_nonnegative(Q_GIVEN=Q_GIVEN)
        q = Q_GIVEN
        tr = (PRICE or 0) * q
        vc = LINEAR*q + QUADRATIC*q*q
        tc = FIXED + vc
        print("\nВыпуск задан, считаем показатели, а не ищем оптимум:")
        print(f"Q={fmt(q)}.")
        print(f"TR=PQ={fmt(tr)}.")
        print(f"VC={fmt(vc)}, TC={fmt(tc)}.")
        if PRICE is None:
            print("PRICE не задана: прибыль и излишек производителя численно не определяются.")
        else:
            print(f"π=TR−TC={fmt(tr-tc)}.")
            print(f"PS=TR−VC={fmt(tr-vc)}.")
        return None

    if PRICE is None:
        raise ValueError("Для MODE='optimum' нужно задать PRICE.")

    require_nonnegative(PRICE=PRICE)
    result = quadratic_firm(FIXED, LINEAR, QUADRATIC, PRICE)

    step("1", "Составляем функцию прибыли")
    print(f"π(Q)=PQ−TC(Q)={fmt(PRICE)}Q−({fmt(FIXED)}+{fmt(LINEAR)}Q+{fmt(QUADRATIC)}Q²).")
    print(f"π(Q)=({fmt(PRICE-LINEAR)})Q−{fmt(QUADRATIC)}Q²−{fmt(FIXED)}.")
    print(f"π'(Q)=P−MC={fmt(PRICE)}−({fmt(LINEAR)}+2·{fmt(QUADRATIC)}Q).")
    print(f"π''(Q)=−2d=−{fmt(2*QUADRATIC)}<0, значит найденный внутренний максимум единственный.")

    step("2", "Находим оптимальный выпуск")
    print("Если P>MC(0)=c, то P=MC(Q*) и Q*=(P−c)/(2d).")
    print("Если P≤c, фирма выбирает Q*=0.")
    print(f"Q*={fmt(result['q'])}.")
    if result["q"] == 0:
        print("При такой цене производство невыгодно; фирма выбирает нулевой выпуск.")
    else:
        print(f"Проверка: MC(Q*)={fmt(result['mc'])}=P.")

    step("3", "Считаем выручку, затраты и прибыль")
    print(f"TR=PQ={fmt(result['tr'])}.")
    print(f"VC=cQ+dQ²={fmt(result['vc'])}.")
    print(f"TC=F+VC={fmt(result['tc'])}.")
    print(f"πmax=TR−TC={fmt(result['profit'])}.")

    step("4", "Считаем излишек производителя")
    print(f"PS=TR−VC={fmt(result['producer_surplus'])}.")
    print("Графически PS — площадь между горизонтальной ценой P и кривой MC")
    print("на отрезке от Q=0 до Q=Q*.")
    print(f"Постоянные издержки F={fmt(FIXED)}.")
    print("Связь показателей: π=PS−F.")
    print(f"Проверка: {fmt(result['producer_surplus'])}−{fmt(FIXED)}={fmt(result['profit'])}.")

    step("5", "Проверяем средние издержки и остановку производства")
    print(f"AVC(Q*)={fmt(result['avc'])}; ATC(Q*)={fmt(result['atc'])}.")
    print(f"Минимальные AVC для этой функции равны c={fmt(LINEAR)}.")
    print("Так как P>c, положительный выпуск допустим.")

    if plot:
        import matplotlib.pyplot as plt
        q = result["q"]
        xmax = max(q * 1.5, 2.0)
        xs = [xmax*i/400 for i in range(1, 401)]
        mc = [LINEAR + 2*QUADRATIC*x for x in xs]
        atc = [FIXED/x + LINEAR + QUADRATIC*x for x in xs]
        fig, ax = plt.subplots(figsize=(7.5, 5.2))
        ax.plot(xs, mc, color="black", lw=2, label="MC")
        ax.plot(xs, atc, color="0.4", lw=1.6, ls="--", label="ATC")
        ax.axhline(PRICE, color="black", lw=1.8, ls=":", label=f"P={fmt(PRICE)}")
        if q > 0:
            shade_x = [xmax*i/400 for i in range(401) if xmax*i/400 <= q]
            if shade_x[-1] < q:
                shade_x.append(q)
            shade_mc = [LINEAR + 2*QUADRATIC*x for x in shade_x]
            ax.fill_between(shade_x, shade_mc, PRICE, where=[PRICE >= z for z in shade_mc],
                            color="0.8", alpha=0.8, label=f"PS={fmt(result['producer_surplus'])}")
            ax.axvline(q, color="black", lw=1, ls=":")
            ax.scatter([q], [PRICE], color="black", s=55, zorder=5)
            ax.annotate(f"Q*={fmt(q)}", (q, PRICE), xytext=(7, 7), textcoords="offset points")
            if math.isfinite(result["atc"]):
                ax.hlines(result["atc"], 0, q, color="0.35", ls="-.", lw=1.2,
                          label=f"ATC(Q*)={fmt(result['atc'])}")
        ax.set(xlim=(0, xmax), ylim=(0, max(PRICE, max(mc))*1.12),
               xlabel="Выпуск Q", ylabel="Цена / издержки",
               title="Оптимальный выпуск и излишек производителя")
        ax.grid(True, alpha=0.25)
        ax.legend(frameon=False, fontsize=8)
        return fig
    return None


if __name__ == "__main__":
    run()
