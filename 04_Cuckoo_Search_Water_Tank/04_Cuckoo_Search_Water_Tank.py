import math
import random

print("Name: Neyati")
print("USN: 1BM24CS350")
print("Cuckoo Search - Minimum Material for a Cylindrical Tank")
random.seed(350)

volume = 1.0
nest_count = 16
discovery_rate = 0.25


def height(radius):
    return volume / (math.pi * radius ** 2)


def area(radius):
    return 2 * math.pi * radius ** 2 + 2 * math.pi * radius * height(radius)


nests = []
for i in range(nest_count):
    nests.append(random.uniform(0.2, 1.2))

for iteration in range(70):
    for i in range(nest_count):
        direction = random.gauss(0, 1)
        scale = abs(random.gauss(0, 1)) + 0.000001
        step = 0.03 * direction / scale ** (1 / 1.5)
        candidate = max(0.2, min(1.2, nests[i] + step))
        if area(candidate) < area(nests[i]):
            nests[i] = candidate

    nests.sort(key=area)
    abandon_count = int(discovery_rate * nest_count)
    for i in range(nest_count - abandon_count, nest_count):
        nests[i] = random.uniform(0.2, 1.2)

radius = min(nests, key=area)
print("Tank capacity: 1000 litres")
print(f"Best radius: {radius:.3f} m")
print(f"Best height: {height(radius):.3f} m")
print(f"Minimum surface area found: {area(radius):.3f} sq m")
