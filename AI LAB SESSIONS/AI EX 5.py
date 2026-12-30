def is_valid(m, c):
    if m < 0 or c < 0 or m > 3 or c > 3:
        return False

    if m > 0 and m < c:
        return False

    mr = 3 - m
    cr = 3 - c

    if mr > 0 and mr < cr:
        return False

    return True

def dfs(state, visited, path):
    if state == (0, 0, 0):
        path.append(state)
        return True

    visited.add(state)
    m, c, boat = state

    moves = [(1,0), (2,0), (0,1),
             (0,2), (1,1)]

    for dm, dc in moves:
        if boat == 1:
            new_state = (m-dm, c-dc, 0)
        else:
            new_state = (m+dm, c+dc, 1)

        nm, nc, nb = new_state

        if is_valid(nm, nc) and new_state not in visited:
            if dfs(new_state, visited, path):
                path.append(state)
                return True

    return False

visited = set()
path = []

start = (3, 3, 1)

if dfs(start, visited, path):
    path.reverse()

    print("Missionaries and Cannibals Solution:")
    for state in path:
        m, c, boat = state
        side = "Left" if boat == 1 else "Right"

        print("Missionaries:", m,
              "Cannibals:", c,
              "Boat:", side)
else:
    print("No solution found")
