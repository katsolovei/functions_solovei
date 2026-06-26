def calculate_net_profit(revenue, fixed_costs):
    profit = revenue - fixed_costs

    if profit < 0:
        return 0

    tax = profit * 0.18
    net_profit = profit - tax
    return net_profit

result1 = calculate_net_profit(45000, 15000)
print(result1)
result2 = calculate_net_profit(20000, 30000)
print(result2)