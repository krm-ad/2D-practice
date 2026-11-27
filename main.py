import random

# 1
n = int(input())
m = int(input())
matrix = [[0] * m for _ in range(n)]
num = 1
for i in range(n):
    for j in range(m):
        matrix[i][j] = num
        num += 1
print("Initialized 2D array:")
for row in matrix:
    for item in row:
        print(f"{item:4}", end="")
    print()

# 2
n, m = map(int, input().split())
matrix = [[0] * m for _ in range(n)]
num = 1
for j in range(m):
    for i in range(n):
        matrix[i][j] = num
        num += 1
print("Initialized 2D array:")
for row in matrix:
    for item in row:
        print(f"{item:4}", end="")
    print()

# 3
def sum_row(row):
    total = 0
    for x in row:
        total += x
    return total

n = int(input())
m = int(input())
matrix = [[random.randint(1, 100) for _ in range(m)] for _ in range(n)]
print("Matrix:")
for row in matrix:
    for item in row:
        print(f"{item:4}", end="")
    print()
print("Rows sum:")
for row in matrix:
    print(sum_row(row), end=" ")
print()

# 4
n = int(input())
m = int(input())
matrix = [[random.randint(1, 100) for _ in range(m)] for _ in range(n)]
transposed = [[0] * n for _ in range(m)]
for i in range(n):
    for j in range(m):
        transposed[j][i] = matrix[i][j]
print("Array:")
for row in matrix:
    for item in row:
        print(f"{item:4}", end="")
    print()
print("Transposed Matrix:")
for row in transposed:
    for item in row:
        print(f"{item:4}", end="")
    print()

# 5
n = int(input())
matrix = [[0] * n for _ in range(n)]
for i in range(n):
    matrix[i][i] = 1
    matrix[i][n - 1 - i] = 1
print("Filled Matrix:")
for row in matrix:
    for item in row:
        print(item, end=" ")
    print()


