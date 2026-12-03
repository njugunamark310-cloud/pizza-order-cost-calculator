# Pizza Order Cost Calculator

# 1. Get customer order details

pizza_size = input("Choose your pizza size (small or large): ")

toppings = int(input("How many extra toppings would you like? "))

distance = float(input("How many miles is the delivery"))

# 2. Calculate pizza base cost

if pizza_size == "small":
    base_cost =8
elif pizza_size == "large":
    base_cost =12

# 3. Calculate topping cost

toppings_cost = toppings * 1

# 4. Calculate delivery fee

if distance <= 5:
    delivery_fee = 2
else:
    delivery_fee = 2 + (distance - 5)

# 5. Calculate total cost

total_cost = base_cost + toppings_cost + delivery_fee

# 6. Display the final cost

print(f"Your total pizza order cost is: ${total_cost:.2f}")

