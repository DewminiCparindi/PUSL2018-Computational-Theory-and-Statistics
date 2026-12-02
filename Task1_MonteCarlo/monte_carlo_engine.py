import random

# Generate arrow coordinates
def generate_arrow():
    x = random.uniform(-1, 1)
    y = random.uniform(-1, 1)
    return x, y

# Check whether an arrow hits the circular target
def is_hit(x, y, radius=1.0):
    return x**2 + y**2 <= radius**2

# Simulate multiple arrows
def simulate_arrows(n, radius=1.0):
    # Validate the number of arrows
    if not isinstance(n, int) or n <= 0:
        raise ValueError("Number of arrows must be a positive integer.")
    # Validate the target radius
    if not 0 < radius <= 1:
        raise ValueError("Radius must be greater than 0 and no greater than 1.")
    hits = 0

    for i in range(n):
        x, y = generate_arrow()

        if is_hit(x, y, radius):
            hits += 1

    misses = n - hits
    return hits, misses

if __name__ == "__main__":
    print("=" * 45)
    print("     MONTE CARLO ARCHERY SIMULATION")
    print("=" * 45)
    n = int(input("Enter the number of arrows: "))
    radius = float(input("Enter the target radius: "))
    hits, misses = simulate_arrows(n, radius)
    print("\n----------- SIMULATION RESULTS -----------")
    print("Total arrows  :", n)
    print("Target radius :", radius, "m")
    print("Total hits    :", hits)
    print("Total misses  :", misses)
    print("=" * 45)