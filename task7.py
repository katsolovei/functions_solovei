BASE_DISCOUNT = 0.05
def calculate_customer_discount(amount):
    return amount - amount*BASE_DISCOUNT

def calculate_vip_discount(amount):
    vip_discount = 0.2
    return amount - amount*vip_discount
print(calculate_customer_discount(1000))
print(calculate_vip_discount(1000))