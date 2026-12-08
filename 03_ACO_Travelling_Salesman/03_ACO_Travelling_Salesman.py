print("Name: Neyati")
print("USN: 1BM24CS350")
print("ACO - Travelling Salesman Problem")
print()

import math
import random

rng = random.Random(350)
cities = [(0, 0), (2, 6), (6, 7), (8, 3), (5, 0)]
n = len(cities)
distance = [[math.dist(a, b) for b in cities] for a in cities]
trail = [[1.0] * n for _ in cities]
best, best_cost = None, float("inf")

for _ in range(50):
    tours = []
    for _ in range(10):
        route = [rng.randrange(n)]
        remaining = [i for i in range(n) if i != route[0]]
        while remaining:
            current = route[-1]
            weights = [trail[current][j] / distance[current][j] ** 2
                       for j in remaining]
            target = rng.choices(remaining, weights=weights)[0]
            route.append(target)
            remaining.remove(target)

        route.append(route[0])
        cost = sum(distance[a][b] for a, b in zip(route, route[1:]))
        tours.append((route, cost))
        if cost < best_cost:
            best, best_cost = route, cost

    for row in trail:
        for j in range(n):
            row[j] *= 0.5
    for route, cost in tours:
        for a, b in zip(route, route[1:]):
            trail[a][b] += 1 / cost
            trail[b][a] += 1 / cost

print("Best tour:", " -> ".join("ABCDE"[i] for i in best))
print(f"Total distance: {best_cost:.2f} units")
