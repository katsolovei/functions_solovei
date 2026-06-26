transfers = [50, 1500, 3200, 15, 25000, 400, 31000]
suspicious = list(filter(lambda t: t < 100 or t > 20000, transfers))
print(*suspicious)