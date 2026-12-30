def hill_climbing(start):
    current = start

    while True:
        neighbors = [current + 1, current - 1]
        best = max(neighbors)

        if best <= current:
            break

        current = best

    return current

result = hill_climbing(0)

print("Maximum Value:", result)
