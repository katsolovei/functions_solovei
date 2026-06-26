def analyse_stores(target_sales, *revenues):
    total_revenues = sum(revenues)
    completed_plan = 0
    for i in revenues:
        if i > target_sales:
            completed_plan += 1


    return total_revenues,  completed_plan
total_revenues,  completed_plan = analyse_stores(50000, 45000, 52000, 60000, 30000)
print(f"Sales: {total_revenues}, completed: {completed_plan}")