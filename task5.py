def analyse_stores(target_sales, *revenues):
    total_revenues = sum(revenues)
    completed_plan = 0
    for i in revenues:
        if i > target_sales:
            completed_plan += 1


    print(f"Total revenues: {total_revenues}")
    print(f"Completed plan: {completed_plan}")
analyse_stores(50000, 45000, 52000, 60000, 30000)