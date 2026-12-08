import math
import random

print("Name: Neyati")
print("USN: 1BM24CS350")
print("Genetic Algorithm - Travelling Salesman Problem")
random.seed(350)

cities = {"A": (0, 0), "B": (0, 3), "C": (4, 4), "D": (6, 1), "E": (3, -2)}
other_cities = ["B", "C", "D", "E"]
population_size = 12


def distance(route):
    tour = ["A"] + route + ["A"]
    total = 0
    for i in range(len(tour) - 1):
        x1, y1 = cities[tour[i]]
        x2, y2 = cities[tour[i + 1]]
        total += math.hypot(x2 - x1, y2 - y1)
    return total


population = []
for i in range(population_size):
    population.append(random.sample(other_cities, len(other_cities)))

for generation in range(30):
    population.sort(key=distance)
    next_population = [population[0]]
    while len(next_population) < population_size:
        parent1, parent2 = random.sample(population[:6], 2)
        child = parent1[:2]
        for city in parent2:
            if city not in child:
                child.append(city)
        if random.random() < 0.25:
            i, j = random.sample(range(len(child)), 2)
            child[i], child[j] = child[j], child[i]
        next_population.append(child)
    population = next_population

best = min(population, key=distance)
print("Best tour:", " -> ".join(["A"] + best + ["A"]))
print(f"Total distance: {distance(best):.2f} units")
