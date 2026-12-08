from concurrent.futures import ThreadPoolExecutor

print("Name: Neyati")
print("USN: 1BM24CS350")
print("Parallel Cellular Algorithm - Image Edge Detection")

image = [[0] * 8 for _ in range(8)]
for row in range(2, 6):
    for col in range(2, 6):
        image[row][col] = 200

threshold = 100
rows, cols = len(image), len(image[0])


def detect_row(row):
    result = [0] * cols
    for col in range(1, cols - 1):
        center = image[row][col]
        gradient = 0
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr != 0 or dc != 0:
                    difference = abs(center - image[row + dr][col + dc])
                    gradient = max(gradient, difference)
        if gradient >= threshold:
            result[col] = 255
    return result


with ThreadPoolExecutor(max_workers=4) as pool:
    middle_rows = list(pool.map(detect_row, range(1, rows - 1)))

edges = [[0] * cols] + middle_rows + [[0] * cols]
print("Threshold:", threshold)
print("Input image:")
for row in image:
    print(" ".join(f"{pixel:3d}" for pixel in row))

print("Edge map (255 = edge, 0 = background):")
for row in edges:
    print(" ".join(f"{pixel:3d}" for pixel in row))
print("Edge pixels:", sum(row.count(255) for row in edges))
