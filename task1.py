def calculate_roi(profit, investment):
    roi = (profit / investment) * 100
    return roi

campaign_roi = calculate_roi(5000, 20000)
total_roi_bonus = campaign_roi * 1000
print(total_roi_bonus)