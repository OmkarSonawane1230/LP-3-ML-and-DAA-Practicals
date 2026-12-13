# Practical 3: Fractional Knapsack Problem (Greedy Method)
# Time: O(n log n); space: O(n) for sorting the items.
items = [(10, 60), (20, 100), (30, 120)]  # (weight, value)
capacity = 50
items.sort(key=lambda item: item[1] / item[0], reverse=True)
profit = 0

for weight, value in items:
    if capacity == 0:
        break
    amount = min(weight, capacity)
    fraction = amount / weight
    profit += value * fraction
    capacity -= amount
    print(f"Weight {weight}: take {fraction:.2f}")

print(f"Maximum profit: {profit:.2f}")
