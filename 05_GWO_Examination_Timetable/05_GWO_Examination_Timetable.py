import random

print("Name: Neyati")
print("USN: 1BM24CS350")
print("Grey Wolf Optimizer - Exam Timetable")
random.seed(350)

subjects = ["AI", "Networks", "Algorithms", "Design", "Data Science"]
slots = ["Monday 9 AM", "Monday 2 PM", "Tuesday 9 AM"]
conflicts = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 4), (3, 4)]
wolf_count = 12
iterations = 35


def clashes(wolf):
    count = 0
    for first, second in conflicts:
        if round(wolf[first]) == round(wolf[second]):
            count += 1
    return count


wolves = []
for i in range(wolf_count):
    wolf = []
    for subject in subjects:
        wolf.append(random.uniform(0, len(slots) - 1))
    wolves.append(wolf)

best = min(wolves, key=clashes)[:]
for iteration in range(iterations):
    wolves.sort(key=clashes)
    alpha, beta, delta = wolves[:3]
    a = 2 * (1 - iteration / iterations)

    for i in range(3, wolf_count):
        for j in range(len(subjects)):
            current = wolves[i][j]
            total = 0
            for leader in (alpha, beta, delta):
                pull = a * (2 * random.random() - 1)
                distance = abs(2 * random.random() * leader[j] - current)
                total += leader[j] - pull * distance
            average = total / 3
            wolves[i][j] = max(0, min(len(slots) - 1, average))

    candidate = min(wolves, key=clashes)
    if clashes(candidate) < clashes(best):
        best = candidate[:]

for i in range(len(subjects)):
    print(f"{subjects[i]}: {slots[round(best[i])]}")
print("Conflicting subject pairs in the same slot:", clashes(best))
