from collections import deque

def water_jug():
    start = (0, 0)
    goal = 2

    queue = deque([(start, [])])
    visited = set()

    while queue:
        (x, y), path = queue.popleft()

        if (x, y) in visited:
            continue

        visited.add((x, y))
        path = path + [(x, y)]

        if x == goal:
            print("Solution Steps:")
            for state in path:
                print("4 Gallon:", state[0],
                      "3 Gallon:", state[1])
            return

        next_states = [
            (4, y),
            (x, 3),
            (0, y),
            (x, 0),
            (x - min(x, 3-y), y + min(x, 3-y)),
            (x + min(y, 4-x), y - min(y, 4-x))
        ]

        for state in next_states:
            if state not in visited:
                queue.append((state, path))

water_jug()
