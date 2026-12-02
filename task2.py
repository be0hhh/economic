#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ЗАДАЧА 2. СПРОС МАРШАЛЛА, ЭФФЕКТ ХИКСА И ЭЛАСТИЧНОСТИ

Формулировка варианта:
    U(x,y)=x^0.25*y^0.75,
    I=160, Px=2, Py=4.
    Затем цена x повышается до Px'=4.

Нужно:
    1) найти исходный спрос Маршалла;
    2) найти спрос после изменения цены;
    3) найти точку Хикса и отделить эффект замены от эффекта дохода;
    4) найти компенсирующий бюджет;
    5) найти перекрёстную эластичность спроса на y по Px;
    6) найти эластичность спроса на x по доходу.

Формулы:
    MRS = Ux/Uy = (a/b)*(y/x) = Px/Py.
    xM = [a/(a+b)]*I/Px.
    yM = [b/(a+b)]*I/Py.
    Эффект замены: E1 -> E3 (полезность фиксирована).
    Эффект дохода: E3 -> E2.

НАСТРОЙКИ — МЕНЯТЬ ТОЛЬКО ЭТОТ БЛОК:
"""

MODE = "full"          # full | marshall | elasticities | recover_income
A = 0.25               # показатель x
B = 0.75               # показатель y
INCOME = 160.0         # исходный бюджет
PX = 2.0               # исходная цена x
PY = 4.0               # исходная цена y
PX_NEW = 4.0           # новая цена x; None -> цена не меняется
PY_NEW = None          # новая цена y; None -> прежняя цена
INCOME_NEW = None      # новый бюджет; None -> прежний бюджет

# Используется только при MODE="recover_income":
X_GIVEN = 20.0
Y_GIVEN = 30.0


from run import (
    fmt, heading, step, require_positive, close,
    cobb_douglas_marshall, cobb_douglas_hicks,
)


def run(plot: bool = False, mode: str | None = None):
    selected_mode = mode or MODE
    allowed = ("full", "marshall", "elasticities", "recover_income")
    if selected_mode not in allowed:
        raise ValueError(f"task2: MODE должен быть одним из {allowed}.")

    require_positive(A=A, B=B, INCOME=INCOME, PX=PX, PY=PY)

    heading("ЗАДАЧА 2. СПРОС МАРШАЛЛА И ХИКСА")
    print(f"U=x^{fmt(A)}·y^{fmt(B)}, I={fmt(INCOME)}, "
          f"Px={fmt(PX)}, Py={fmt(PY)}.")
    print("При необходимости измени параметры в начале task2.py.")

    if selected_mode == "recover_income":
        require_positive(X_GIVEN=X_GIVEN, Y_GIVEN=Y_GIVEN)
        step("1", "Восстанавливаем бюджет по заданному набору")
        recovered_income = PX * X_GIVEN + PY * Y_GIVEN
        mrs_value = (A / B) * (Y_GIVEN / X_GIVEN)
        price_ratio = PX / PY
        print(f"I = Px·x + Py·y = {fmt(PX)}·{fmt(X_GIVEN)} + "
              f"{fmt(PY)}·{fmt(Y_GIVEN)} = {fmt(recovered_income)}.")
        print(f"MRS = (a/b)·(y/x) = {fmt(mrs_value)}.")
        print(f"Px/Py = {fmt(price_ratio)}.")
        print("Набор является внутренним оптимумом, если MRS=Px/Py.")
        print("Проверка:", "выполнена" if close(mrs_value, price_ratio) else "не выполнена")
        return None

    step("1", "Выводим спрос Маршалла")
    share_x = A / (A + B)
    share_y = B / (A + B)
    print("Из условия касания:")
    print("MRS=(a/b)·(y/x)=Px/Py.")
    print("Совместно с бюджетом Px·x+Py·y=I получаем:")
    print(f"xM = {fmt(share_x)}·I/Px.")
    print(f"yM = {fmt(share_y)}·I/Py.")
    x1, y1 = cobb_douglas_marshall(A, B, INCOME, PX, PY)
    utility_1 = x1 ** A * y1 ** B
    print(f"E1 = ({fmt(x1)}; {fmt(y1)}).")
    print(f"U1 = x1^a·y1^b = {fmt(utility_1)}.")

    if selected_mode == "marshall":
        return None

    if selected_mode == "elasticities":
        step("2", "Считаем эластичности")
        print("xM пропорционален I и обратно пропорционален Px.")
        print("yM пропорционален I и обратно пропорционален Py.")
        print("ε(x,Px) = −1.")
        print("ε(y,Py) = −1.")
        print("ε(y,Px) = 0; ε(x,Py) = 0.")
        print("ε(x,I) = 1; ε(y,I) = 1.")
        print("Для задания: перекрёстная ε(y,Px)=0, ε(x,I)=1.")
        print("По обычному спросу Маршалла блага независимы.")
        print("Компенсированный эффект замены может быть ненулевым — это другой показатель.")
        return None

    px_new = PX if PX_NEW is None else PX_NEW
    py_new = PY if PY_NEW is None else PY_NEW
    income_new = INCOME if INCOME_NEW is None else INCOME_NEW
    require_positive(PX_NEW=px_new, PY_NEW=py_new, INCOME_NEW=income_new)

    step("2", "Находим новый оптимум Маршалла E2")
    x2, y2 = cobb_douglas_marshall(A, B, income_new, px_new, py_new)
    utility_2 = x2 ** A * y2 ** B
    print(f"Новые параметры: I'={fmt(income_new)}, Px'={fmt(px_new)}, Py'={fmt(py_new)}.")
    print(f"E2 = ({fmt(x2)}; {fmt(y2)}), U2={fmt(utility_2)}.")

    if close(px_new, PX) and close(py_new, PY) and close(income_new, INCOME):
        print("Цены и бюджет не изменились: E1=E2=E3, эффекты равны нулю.")
        return None

    step("3", "Находим точку Хикса E3")
    print("Сохраняем исходную полезность U1, но используем новые цены.")
    xh, yh, compensated_income = cobb_douglas_hicks(
        A, B, utility_1, px_new, py_new
    )
    print(f"k=(b/a)·(Px'/Py') = {fmt((B/A)*(px_new/py_new))}.")
    print("yH=k·xH; xH=(U1/k^b)^(1/(a+b)).")
    print(f"E3 = ({fmt(xh)}; {fmt(yh)}).")
    print(f"Проверка полезности: UH={fmt(xh**A*yh**B)} ≈ U1={fmt(utility_1)}.")

    step("4", "Эффект замены и эффект дохода")
    dx_sub, dy_sub = xh - x1, yh - y1
    dx_income, dy_income = x2 - xh, y2 - yh
    print(f"Эффект замены E1→E3: Δx={fmt(dx_sub)}, Δy={fmt(dy_sub)}.")
    print(f"Эффект дохода E3→E2: Δx={fmt(dx_income)}, Δy={fmt(dy_income)}.")
    print(f"Общий эффект E1→E2: Δx={fmt(x2-x1)}, Δy={fmt(y2-y1)}.")

    step("5", "Компенсирующий бюджет")
    compensation = compensated_income - INCOME
    print(f"IH=Px'·xH+Py'·yH={fmt(compensated_income)}.")
    print(f"ΔIH=IH−I={fmt(compensation)}.")
    if compensation > 0:
        print("Чтобы сохранить исходную полезность после изменения цен, бюджет нужно увеличить.")
    elif compensation < 0:
        print("Для сохранения исходной полезности бюджет можно уменьшить.")
    else:
        print("Компенсация бюджета не требуется.")

    step("6", "Эластичности при исходных ценах и бюджете")
    print("Из xM=[a/(a+b)]·I/Px:")
    print("ε(x,I)=1.")
    print("Из yM=[b/(a+b)]·I/Py спрос y не зависит от Px:")
    print("ε(y,Px)=0.")
    print("По обычному спросу Маршалла товары независимы.")
    print("Важно: в точке Хикса изменение y отражает компенсированный эффект замены.")

    if plot:
        import matplotlib.pyplot as plt
        xmax = 1.12 * max(INCOME / PX, income_new / px_new, compensated_income / px_new)
        ymax = 1.12 * max(INCOME / PY, income_new / py_new, compensated_income / py_new)
        fig, ax = plt.subplots(figsize=(7.5, 5.2))
        ax.plot([0, INCOME/PX], [INCOME/PY, 0], color="black", lw=1.8, label="Исходный бюджет")
        ax.plot([0, income_new/px_new], [income_new/py_new, 0],
                color="0.45", lw=1.8, ls="--", label="Новый бюджет")
        ax.plot([0, compensated_income/px_new], [compensated_income/py_new, 0],
                color="black", lw=1.4, ls=":", label="Бюджет Хикса")
        for utility, style, label in (
            (utility_1, "-", "Исходная полезность U1"),
            (utility_2, "-.", "Новая полезность U2"),
        ):
            x_limit = min(xmax, (utility / (ymax ** B)) ** (1 / A))
            xs = [max(x_limit/400, 1e-6) + (x_limit-max(x_limit/400,1e-6))*i/400 for i in range(401)]
            ys = [(utility / x**A) ** (1/B) for x in xs]
            ax.plot(xs, ys, color="0.3", ls=style, lw=1.4, label=label)
        for label, xx, yy, marker in (
            ("E1", x1, y1, "o"), ("E2", x2, y2, "s"), ("E3", xh, yh, "^")
        ):
            ax.scatter([xx], [yy], color="black", marker=marker, s=55, zorder=5)
            ax.annotate(f"{label} ({fmt(xx)}; {fmt(yy)})", (xx, yy),
                        xytext=(6, 7), textcoords="offset points")
        ax.set(xlim=(0, xmax), ylim=(0, ymax), xlabel="x", ylabel="y",
               title="Спрос Маршалла и эффект Хикса")
        ax.grid(True, alpha=0.25)
        ax.legend(frameon=False, fontsize=8)
        return fig
    return None


if __name__ == "__main__":
    run()
