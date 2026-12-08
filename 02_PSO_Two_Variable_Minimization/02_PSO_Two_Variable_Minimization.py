print("Name: Neyati")
print("USN: 1BM24CS350")
print("PSO - Function Minimization")
print()

import random

rng = random.Random(350)

def objective(point):
    x, y = point
    return x * x + y * y

positions = [[rng.uniform(-10, 10) for _ in range(2)] for _ in range(20)]
speeds = [[rng.uniform(-1, 1) for _ in range(2)] for _ in positions]
personal = [p[:] for p in positions]
best = min(personal, key=objective)[:]

for _ in range(100):
    for i, point in enumerate(positions):
        for j in range(2):
            own = personal[i][j] - point[j]
            social = best[j] - point[j]
            speeds[i][j] = (0.6 * speeds[i][j]
                            + 1.4 * rng.random() * own
                            + 1.4 * rng.random() * social)
            point[j] = max(-10, min(10, point[j] + speeds[i][j]))
        if objective(point) < objective(personal[i]):
            personal[i] = point[:]
        if objective(personal[i]) < objective(best):
            best = personal[i][:]

print("Objective: f(x, y) = x^2 + y^2")
print(f"x = {best[0]:.6f}, y = {best[1]:.6f}")
print(f"Minimum value found: {objective(best):.3e}")
