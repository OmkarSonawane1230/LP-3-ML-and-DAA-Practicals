"""Practical 4: Gradient Descent to Minimize y = (x + 3)^2."""

# 1. Import libraries
import matplotlib.pyplot as plt


def main():
    # 2. Set parameters
    x = 2.0
    learning_rate = 0.1
    iterations = 30

    # 3. Define function and gradient
    f = lambda val: (val + 3) ** 2
    grad = lambda val: 2 * (val + 3)

    # 4. Run gradient descent
    x_values = [x]
    for step in range(1, iterations + 1):
        x = x - learning_rate * grad(x)
        x_values.append(x)
        print(f"Step {step:02d}: x = {x:.5f}, y = {f(x):.5f}")

    # 5. Print result
    print("\n--- Gradient Descent ---")
    print(f"Minimum x  : {x:.5f}")
    print(f"Minimum y  : {f(x):.5f}")

    # 6. Plot convergence
    curve_x = [v / 10 for v in range(-60, 21)]
    curve_y = [f(v) for v in curve_x]
    plt.plot(curve_x, curve_y, label="y = (x + 3)^2")
    plt.scatter(x_values, [f(v) for v in x_values], color="red", label="Steps")
    plt.title("Gradient Descent")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    plt.grid(True)
    plt.show()


if __name__ == "__main__":
    main()
