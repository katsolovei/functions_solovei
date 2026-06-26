def rate_credit(income, debt):
    if income <= 0:
        return "Відмовлено: некоректний дохід"
    debt_ratio = debt / income *100
    if debt_ratio > 40:
        return "Відмовлено: високе кредитне навантаження"
    return "Схвалено"
print(rate_credit(18000, 18000))