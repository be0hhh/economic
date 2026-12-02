from math import isclose, sqrt
from pathlib import Path

import matplotlib.pyplot as plt


BLUE = "#235789"
ORANGE = "#a84f18"
GREEN = "#107568"
PURPLE = "#7152a4"


def main():
    with plt.rc_context({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False}):
        figures = [
            task1(alpha=0.5, beta=0.5, level=2),
            task2(a=0.25, b=0.75, income=160, px=2, py=4, new_px=4),
            task3(a=2, b=1, income=12, py=1),
            task4(a=0.5, b=0.5, income_now=400, income_later=100, rate=0.10),
            task5(fixed=18, linear=4, quadratic=1, price=16),
        ]
        output = Path(__file__).resolve().parent / "plots"
        output.mkdir(exist_ok=True)
        for number, figure in enumerate(figures, 1):
            figure.savefig(output / f"task_{number}.png", dpi=160)
        print(f"\nРисунки сохранены в {output}")
        if plt.get_backend().lower() != "agg":
            plt.show()


def fmt(value):
    return f"{value:.2f}".rstrip("0").rstrip(".").replace(".", ",")


def pair(point):
    return f"({fmt(point[0])}; {fmt(point[1])})"


def samples(start, stop):
    return [start + (stop - start) * step / 300 for step in range(301)]


def chart(title, xlabel="x", ylabel="y"):
    fig, ax = plt.subplots(figsize=(8.4, 5.4), layout="constrained")
    ax.set(title=title, xlabel=xlabel, ylabel=ylabel, xlim=(0, None), ylim=(0, None))
    ax.grid(alpha=0.18)
    ax.set_axisbelow(True)
    return fig, ax


def budget(ax, income, px, py, **style):
    ax.plot([0, income / px], [income / py, 0], **style)


def point(ax, xy, label, color, offset=(9, 9), marker="o"):
    ax.scatter(*xy, color=color, marker=marker, s=48, zorder=5, clip_on=False)
    dx, dy = offset
    if xy[0] > 0.72 * ax.get_xlim()[1]:
        dx = -abs(dx)
    ax.annotate(label, xy, xytext=(dx, dy), textcoords="offset points",
                ha="left" if dx >= 0 else "right", color=color)


def task1(alpha, beta, level):
    print("""
1. Кривая безразличия U(x,y) = x^α + y^β, где 0 < α, β < 1, x, y > 0.
   Фиксируем Ū > 0. Из x^α + y^β = Ū получаем y = (Ū − x^α)^(1/β),
   где 0 < x < Ū^(1/α).
   Из Uₓ + Uᵧ·y′ = 0 получаем y′ = −αx^(α−1)/(βy^(β−1)) < 0.
   Дифференцируем ещё раз. Так как Uₓᵧ = 0,
   y″ = −[α(α−1)x^(α−2) + β(β−1)y^(β−2)(y′)²]/[βy^(β−1)] > 0.
   Поэтому кривая убывает и выпукла к началу координат.
   Uₓ = αx^(α−1) > 0 и Uᵧ = βy^(β−1) > 0, значит предпочтения строго монотонны.
   Гессиан диагонален, оба диагональных элемента отрицательны. U строго вогнута на x, y > 0.
   Для A ≠ B и 0 < t < 1 имеем U(tA+(1−t)B) > tU(A)+(1−t)U(B) ≥ min(U(A), U(B)).
   Значит U строго квазивогнута, а предпочтения строго выпуклы.""")

    fig, ax = chart("1. Кривая безразличия")
    xmax = level ** (1 / alpha)
    ymax = level ** (1 / beta)
    xs = samples(0, xmax)
    ys = [max(0, level - x**alpha) ** (1 / beta) for x in xs]
    ax.plot(xs, ys, color=BLUE, lw=2.2, label=f"α = {alpha:g}, β = {beta:g}, Ū = {level:g}")
    ax.scatter([0, xmax], [ymax, 0], facecolors="white", edgecolors=BLUE, zorder=3, clip_on=False)
    ax.set(xlim=(0, 1.08 * xmax), ylim=(0, 1.08 * ymax))
    ax.legend(frameon=False)
    return fig


def task2(a, b, income, px, py, new_px):
    share = a / (a + b)
    x1, y1 = share * income / px, (1 - share) * income / py
    x2, y2 = share * income / new_px, y1
    u1, u2 = x1**a * y1**b, x2**a * y2**b
    ratio = (b / a) * new_px / py
    xh = (u1 / ratio**b) ** (1 / (a + b))
    yh = ratio * xh
    compensation_budget = new_px * xh + py * yh
    compensation = compensation_budget - income
    cross_elasticity = 0 * px / y1
    income_elasticity = (share / px) * income / x1

    print(f"""
2. Спрос и эффект Хикса. U = x^{a:g}·y^{b:g}, I = {income:g}, Pₓ = {px:g}, Pᵧ = {py:g}.
  2.1. ln U = a ln x + b ln y строго вогнута, поэтому условие касания даёт максимум.
       MRS = Uₓ/Uᵧ = a·y/(b·x) = Pₓ/Pᵧ. Тогда Pᵧy = (b/a)Pₓx.
       Подставляем в Pₓx + Pᵧy = I. При s = a/(a+b) получаем
       x* = sI/Pₓ, y* = (1−s)I/Pᵧ. Здесь s = {share:g}.
       x* = {share:g}·{income:g}/{px:g} = {fmt(x1)}, y* = {(1-share):g}·{income:g}/{py:g} = {fmt(y1)}. E₁ = {pair((x1, y1))}.
  2.2. Подставляем Pₓ′ = {new_px:g} в функции спроса при прежнем бюджете.
       x* = {share:g}·{income:g}/{new_px:g} = {fmt(x2)}, y* = {fmt(y2)}. E₂ = {pair((x2, y2))}.
  2.3. Сохраняем исходную полезность U₁ = {fmt(x1)}^{a:g}·{fmt(y1)}^{b:g} ≈ {fmt(u1)}.
       При новых ценах y = kx, где k = (b/a)(Pₓ′/Pᵧ) = {ratio:g}.
       Из (xᴴ)^a·(kxᴴ)^b = U₁ получаем xᴴ = (U₁/k^b)^(1/(a+b)), yᴴ = kxᴴ.
       Подставляем U₁ и k, получаем E₃ ≈ {pair((xh, yh))}.
       Эффект замены E₁ → E₃: Δx ≈ {fmt(xh-x1)}, Δy ≈ {fmt(yh-y1)}.
  2.4. Компенсированный бюджет Iᴴ = Pₓ′xᴴ + Pᵧyᴴ ≈ {fmt(compensation_budget)}.
       Изменение бюджета Iᴴ − I ≈ {fmt(compensation)} ден. ед.
  2.5. y* = (1−s)I/Pᵧ, поэтому ∂y*/∂Pₓ = 0.
       ε(y, Pₓ) = (∂y*/∂Pₓ)·Pₓ/y* = {fmt(cross_elasticity)}. По обычному спросу блага независимы.
  2.6. ∂x*/∂I = s/Pₓ = {share:g}/{px:g}. Умножаем на I/x* = {income:g}/{fmt(x1)}.
       ε(x, I) = {fmt(income_elasticity)}. Спрос на x пропорционален бюджету.""")

    fig, ax = chart("2. Спрос и эффект замены по Хиксу")
    xmax = 1.05 * max(income / px, income / new_px, compensation_budget / new_px)
    ymax = 1.14 * max(income / py, compensation_budget / py)
    ax.set(xlim=(0, xmax), ylim=(0, ymax))
    budget(ax, income, px, py, color=BLUE, lw=2, label="Исходный бюджет")
    budget(ax, income, new_px, py, color=GREEN, lw=2, ls="--", label="Новый бюджет")
    budget(ax, compensation_budget, new_px, py, color=ORANGE, lw=2, ls="-.", label="Бюджет по Хиксу")
    for utility, linestyle, label in [(u1, "-", "Кривая U₁"), (u2, ":", "Кривая U₂")]:
        xs = samples(min(xmax, (utility / ymax**b) ** (1 / a)), xmax)
        ax.plot(xs, [(utility / x**a) ** (1 / b) for x in xs], color=PURPLE, ls=linestyle, lw=1.8, label=label)
    if px == new_px:
        point(ax, (x1, y1), f"E₁ = E₂ = E₃ {pair((x1, y1))}", BLUE)
    else:
        point(ax, (x1, y1), f"E₁ {pair((x1, y1))}", BLUE, (8, 8))
        point(ax, (x2, y2), f"E₂ {pair((x2, y2))}", GREEN, (-8, -19), "s")
        point(ax, (xh, yh), f"E₃ {pair((xh, yh))}", ORANGE, (8, 11), "D")
    ax.legend(frameon=False, loc="upper right")
    return fig


def task3(a, b, income, py):
    threshold = a * py / b
    print(f"""
3. Маршаллианский спрос. U = ax + by, где a = {a:g}, b = {b:g}.
   Ограничения: Pₓx + Pᵧy ≤ M, x, y ≥ 0.
   L = ax + by + λ(M−Pₓx−Pᵧy) + μₓx + μᵧy.
   a − λPₓ + μₓ = 0, b − λPᵧ + μᵧ = 0, где λ, μₓ, μᵧ ≥ 0.
   Дополняющая нежёсткость: λ(M−Pₓx−Pᵧy) = μₓx = μᵧy = 0.
   Бюджет расходуется полностью, так как a, b > 0. Из условий стационарности
   λ ≥ a/Pₓ и λ ≥ b/Pᵧ. Для каждого покупаемого блага соответствующий μ равен нулю,
   поэтому λ равна его предельной полезности на денежную единицу.
   • При a/Pₓ > b/Pᵧ получаем λ = a/Pₓ и μᵧ > 0, значит y = 0 и (x*, y*) = (M/Pₓ; 0).
   • При a/Pₓ < b/Pᵧ получаем λ = b/Pᵧ и μₓ > 0, значит x = 0 и (x*, y*) = (0; M/Pᵧ).
   • Если a/Pₓ = b/Pᵧ = λ, тогда U = λ(Pₓx + Pᵧy) = λM на всём бюджетном отрезке.
   На рисунке M = {income:g}, Pᵧ = {py:g}. При этих ценах граница случаев Pₓ = aPᵧ/b = {threshold:g}.""")

    fig, axes = plt.subplots(1, 3, figsize=(11.5, 4.2), sharex=True, sharey=True, layout="constrained")
    fig.suptitle("3. Оптимум при совершенных заменителях", fontsize=14)
    prices = (threshold / 2, threshold, 1.5 * threshold)
    xmax = 1.12 * income / prices[0]
    ymax = 1.08 * a * income / (b * prices[0])
    titles = ("Только x", "Весь отрезок", "Только y")
    for index, (ax, px, title) in enumerate(zip(axes, prices, titles)):
        xend, yend = income / px, income / py
        utility = max(a * xend, b * yend)
        ax.set(title=f"{title}\nPₓ = {fmt(px)}", xlabel="x", xlim=(0, xmax), ylim=(0, ymax))
        ax.grid(alpha=0.18)
        ax.set_axisbelow(True)
        budget(ax, income, px, py, color=BLUE, lw=4 if index == 1 else 2, label="Бюджет")
        ax.plot([0, utility / a], [utility / b, 0], color=ORANGE, ls="--", lw=1.8, label="Кривая U*")
        if index != 1:
            optimum = (xend, 0) if index == 0 else (0, yend)
            point(ax, optimum, pair(optimum), GREEN, (-9, 38) if index == 0 else (9, 4))
    axes[0].set_ylabel("y")
    axes[1].legend(frameon=False, loc="upper right", fontsize=9)
    return fig


def task4(a, b, income_now, income_later, rate):
    factor = 1 + rate
    wealth = income_now + income_later / factor
    c0 = a / (a + b) * wealth
    c1 = b / (a + b) * factor * wealth
    savings = income_now - c0
    if isclose(income_now, c0, rel_tol=1e-12):
        decision = "Сбережения и заимствования равны нулю."
    elif savings > 0:
        decision = f"Сбережения в текущем периоде ≈ {fmt(savings)}."
    else:
        decision = f"Заимствования в текущем периоде ≈ {fmt(-savings)}."

    print(f"""
4. Два периода. U = C₀^{a:g}·C₁^{b:g}, I₀ = {income_now:g}, I₁ = {income_later:g}, i = {100*rate:g}%.
   Пусть R = 1+i = {factor:g}. Из C₁ = I₁ + R(I₀−C₀) получаем C₀ + C₁/R = W,
   где W = I₀ + I₁/R = {income_now:g} + {income_later:g}/{factor:g} ≈ {fmt(wealth)}.
   Из условия касания a·C₁/(b·C₀) = R следует C₁ = (b/a)R·C₀.
   Подставляем в бюджет. C₀* = [a/(a+b)]·W ≈ {fmt(c0)}.
   C₁* = [b/(a+b)]·R·W ≈ {fmt(c1)}.
   S = I₀ − C₀* ≈ {fmt(savings)}. {decision}""")

    fig, ax = chart("4. Потребление в двух периодах", "Текущее потребление C₀", "Будущее потребление C₁")
    ymax = 1.12 * factor * wealth
    xmax = 1.07 * wealth
    ax.set(xlim=(0, xmax), ylim=(0, ymax))
    budget(ax, wealth, 1, 1 / factor, color=BLUE, lw=2, label="Межвременной бюджет")
    xs = samples(c0 * (c1 / ymax) ** (b / a), xmax)
    ax.plot(xs, [c1 * (c0 / x) ** (a / b) for x in xs], color=PURPLE, ls="--", lw=1.8, label="Кривая U*")
    if isclose(income_now, c0, rel_tol=1e-12):
        point(ax, (c0, c1), f"Оптимум и доходы {pair((c0, c1))}", GREEN)
    else:
        point(ax, (c0, c1), f"Оптимум {pair((c0, c1))}", GREEN)
        offset = (-9, -16) if income_now > wealth / 2 else (9, 9)
        point(ax, (income_now, income_later), f"Доходы {pair((income_now, income_later))}", ORANGE, offset, "s")
    ax.legend(frameon=False, loc="upper right")
    return fig


def task5(fixed, linear, quadratic, price):
    quantity = max(0, (price - linear) / (2 * quadratic))
    revenue = price * quantity
    variable = linear * quantity + quadratic * quantity**2
    total = fixed + variable
    profit = revenue - total
    surplus = revenue - variable

    print(f"""
5. Фирма. TC = {fixed:g} + {linear:g}·Q + {quadratic:g}·Q², цена P = {price:g}.
   π(Q) = PQ − TC(Q), MC = dTC/dQ = {linear:g} + {2*quadratic:g}Q.
   π′ = P − MC, π″ = −{2*quadratic:g} < 0. При P > MC(0) решаем P = MC(Q).
   При P ≤ MC(0) максимум достигается при Q = 0.
   Q* = max(0; ({price:g} − {linear:g})/{2*quadratic:g}) = {fmt(quantity)}.
   TR = P·Q* = {price:g}·{fmt(quantity)} ≈ {fmt(revenue)}.
   VC = {linear:g}·Q* + {quadratic:g}·(Q*)² ≈ {fmt(variable)}, TC = {fixed:g} + VC ≈ {fmt(total)}.
   Максимальная прибыль π = TR − TC ≈ {fmt(revenue)} − {fmt(total)} = {fmt(profit)}.
   Излишек производителя PS = TR − VC ≈ {fmt(revenue)} − {fmt(variable)} = {fmt(surplus)}.
   На рисунке излишек — площадь между P и MC от 0 до Q*.
   При Q* > 0 прибыль равна (P − ATC(Q*))·Q*, где ATC(Q*) = TC(Q*)/Q*.""")

    fig, ax = chart("5. Прибыль и излишек производителя", "Выпуск Q", "Цена и издержки на единицу")
    average = total / quantity if quantity else 0
    xmax = 1.25 * max(quantity, sqrt(fixed / quadratic), 1)
    ymax = 1.14 * max(price, linear + 2 * quadratic * xmax, average)
    ax.set(xlim=(0, xmax), ylim=(0, ymax))
    ax.axhline(price, color=BLUE, lw=2, label=f"Цена P = {fmt(price)}")
    ax.plot([0, xmax], [linear, linear + 2 * quadratic * xmax], color=ORANGE, lw=2, ls="--", label="MC")
    xs = samples(xmax / 500, xmax)
    ax.plot(xs, [fixed / x + linear + quadratic * x for x in xs], color=PURPLE, lw=1.8, ls="-.", label="ATC")
    if quantity:
        ax.fill_between([0, quantity], [linear, price], price, color=GREEN, alpha=0.18, label=f"Излишек = {fmt(surplus)}")
        if not isclose(profit, 0, abs_tol=1e-10):
            label = "Прибыль" if profit > 0 else "Убыток"
            ax.fill_between([0, quantity], average, price, facecolor="none", edgecolor=BLUE, hatch="///",
                            linewidth=0.7, label=f"{label} = {fmt(abs(profit))}")
        ax.vlines(quantity, 0, price, color=BLUE, ls=":", lw=1)
    point(ax, (quantity, price), f"Q* = {fmt(quantity)}", BLUE)
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.12), ncols=3)
    return fig


if __name__ == "__main__":
    main()
