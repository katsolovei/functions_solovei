def calculate_bonus(amount, bonus_rate, min_bonus = 1500):
    bonus = amount * bonus_rate
    if bonus < min_bonus:
        return min_bonus
    return bonus
employee1 = calculate_bonus(50000, 0.05)
print(employee1)
employee2 = calculate_bonus(10000, 0.05, 3000)
print(employee2)