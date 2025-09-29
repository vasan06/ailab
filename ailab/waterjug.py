from collections import deque

def water_jug(a, b, target):
    if target > max(a, b) or target < 0:
        return None

    queue = deque([(0, 0, [])])
    visited = set()
    visited.add((0, 0))

    while queue:
        x, y, path = queue.popleft()

        # Check if we reached the target
        if x == target or y == target:
            return path

        # Possible next states
        states = [
            (a, y, path + ['Fill A']),
            (x, b, path + ['Fill B']),
            (0, y, path + ['Empty A']),
            (x, 0, path + ['Empty B']),
            (x - min(x, b - y), y + min(x, b - y), path + ['Pour A to B']),
            (x + min(y, a - x), y - min(y, a - x), path + ['Pour B to A'])
        ]

        for state in states:
            if state[:2] not in visited:
                visited.add(state[:2])
                queue.append(state)

    return None

if __name__ == "__main__":
    a = 4
    b = 3
    target = 2

    solution = water_jug(a, b, target)

    if solution:
        print("Solution found:")
        for step, action in enumerate(solution, 1):
            print(f"{step}. {action}")
    else:
        print("No solution exists")
