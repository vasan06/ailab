import random

def expectimax(state, depth, player):
    # Base case: stop recursion
    if depth == 0 or isinstance(state, (int, float)):
        return state

    if player == "max":
        roll_value = expectimax("roll", depth - 1, "chance")
        safe_value = 6
        return max(roll_value, safe_value)

    elif player == "chance" and state == "roll":
        outcomes = [1, 2, 3, 4, 5, 6]
        return sum(expectimax(0, depth - 1, "max") for o in outcomes) / 6


# Example run
value = expectimax("root", depth=2, player="max")
print("Best expected value:", value)
