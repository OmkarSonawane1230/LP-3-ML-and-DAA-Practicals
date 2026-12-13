import matplotlib.pyplot as plt

# Set the initial value, learning rate, and number of updates.
x = 2.0
learning_rate = 0.1
iterations = 30
x_values = [x]
for step in range(iterations):
    gradient = 2 * (x + 3)  # Derivative of (x + 3)^2
    x = x - learning_rate * gradient
    x_values.append(x)
    print(f"Step {step + 1:02d}: x={x:.5f}, y={(x + 3) ** 2:.5f}")
print(f"\nMinimum is near x={x:.5f}, y={(x + 3) ** 2:.5f}")

# Plot the objective function and the values visited by gradient descent.
curve_x = [i / 10 for i in range(-60, 21)]
curve_y = [(value + 3) ** 2 for value in curve_x]
plt.plot(curve_x, curve_y, label="y = (x + 3)^2")
plt.scatter(x_values, [(value + 3) ** 2 for value in x_values], color="red", label="Steps")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.grid(True)
plt.show()