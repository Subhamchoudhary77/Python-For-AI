# Create a function that calculates the final order amount after applying a discount.

# Requirements:
# 1. Function name: calculate_order_total
# 2. Accept price and discount_percentage.
# 3. Calculate the discount amount.
# 4. Subtract the discount from the original price.
# 5. Return the final amount.

def calculate_order_total(price, discount_percentage):
    if price < 0 or not 0 <= discount_percentage <= 100:
        raise ValueError("Invalid price or discount")
    discount_calculation = price * discount_percentage / 100
    final_amount = price - discount_calculation

    return final_amount

print(calculate_order_total(1000, 10))