from heapq import heappush, heappop

initial = (1, 2, 3,
           4, 0, 6,
           7, 5, 8)

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

def heuristic(state):
    return sum(state[i] != 0 and state[i] != goal[i]
               for i in range(9))

def get_neighbors(state):
    zero = state.index(0)
    row, col = divmod(zero, 3)
    moves = []

    for dr, dc in [(0,1), (0,-1), (1,0), (-1,0)]:
        r, c = row + dr, col + dc

        if 0 <= r < 3 and 0 <= c < 3:
            new_pos = r * 3 + c
            temp = list(state)
            temp[zero], temp[new_pos] = temp[new_pos], temp[zero]
            moves.append(tuple(temp))

    return moves

def solve():
    pq = []
    heappush(pq, (heuristic(initial), 0, initial, []))
    visited = set()

    while pq:
        f, cost, state, path = heappop(pq)

        if state in visited:
            continue

        visited.add(state)
        path = path + [state]

        if state == goal:
            for step in path:
                for i in range(0, 9, 3):
                    print(step[i:i+3])
                print()
            print("Goal Reached!")
            return

        for neighbor in get_neighbors(state):
            if neighbor not in visited:
                g = cost + 1
                heappush(pq, (g + heuristic(neighbor),
                              g, neighbor, path))

    print("No solution found")

solve()
