def calculate_premia(*deals):
    total = 0
    for deal in deals:
        if deal < 10000:
            premia = 0
        elif 10000 <= deal <= 50000:
            premia = deal*0.05
            total += premia
        else:
           premia = deal * 0.1
           total += premia
    return total
result = calculate_premia(5000, 12000, 60000, 8000)
print (result)

