matrix = [[1, 2, 3], [4, 5, 6]]

result = [
    f"{i}-{x}:{'EVEN' if x % 2 == 0 else 'ODD'}:{x**2}:{'prime' if x > 1 and all(x % d != 0 for d in range(2, x)) else 'not_prime'}"
    for i, row in enumerate(matrix)
    for x in row
    if x > 1
]

print(result)