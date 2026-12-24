#!/usr/bin/env python3
# LeetCode #3522: Calculate Score After
# Performing Instructions -- Python mirror
# of the star arm: direct simulation with a
# visited flag per instruction. Start at
# i = 0 with score 0; "add" adds values[i]
# and moves to i + 1, "jump" moves to
# i + values[i]; stop out of bounds or on
# an already-executed instruction.


def calculate_score(instructions, values):
    n = len(instructions)
    visited = [False] * n
    i = 0
    score = 0
    while 0 <= i < n and not visited[i]:
        visited[i] = True
        if instructions[i] == "add":
            score += values[i]
            i += 1
        else:
            i += values[i]
    return score


def fold_score(check, got):
    return (check * 131 + got + 100000) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 12
    instructions = []
    values = []
    for _i in range(n):
        seed, r = next_random(seed)
        if r % 2 == 0:
            instructions.append("add")
        else:
            instructions.append("jump")
        seed, r = next_random(seed)
        values.append(r % 13 - 6)
    return seed, instructions, values


def big_case():
    instructions = []
    values = []
    for i in range(3000):
        if i % 97 == 96:
            instructions.append("jump")
            values.append(2)
        else:
            instructions.append("add")
            values.append((i * 37) % 11 - 5)
    return instructions, values


def main():
    cases = [
        (["jump", "add", "add", "jump",
          "add", "jump"], [2, 1, 3, 1, -2, -3]),
        (["jump", "add", "add"], [3, 1, 1]),
        (["jump"], [0]),
        (["add"], [5]),
        (["add"], [-7]),
        (["add", "add", "add"], [1, 2, 3]),
        (["jump", "add"], [-1, 10]),
        (["jump", "add"], [1, 10]),
        (["jump", "add"], [2, 10]),
        (["add", "jump", "add"], [4, -1, 100]),
        (["add", "jump", "add", "add"],
         [3, 2, 100, 7]),
        (["jump", "jump", "add"], [1, -1, 9]),
        (["add", "add", "jump", "add"],
         [1, 2, -2, 50]),
        (["jump", "add", "jump", "add"],
         [2, 5, -1, 6]),
        (["add", "jump"], [0, 0]),
        (["add", "add"], [-3, -4]),
        (["jump", "jump", "jump", "add"],
         [2, 1, -1, 8]),
        (["add", "jump", "add", "jump"],
         [2, 1, 3, -3]),
    ]
    shown = [str(calculate_score(ins, vals))
             for ins, vals in cases]
    print(" ".join(shown))
    big_ins, big_vals = big_case()
    print(f"big case: checksum "
          f"{fold_score(0, calculate_score(big_ins, big_vals))}")
    # 1000 random cases from the LCG (seed
    # 3522), generated as in random_case.
    seed = 3522
    check = 0
    for _case in range(1000):
        seed, instructions, values = \
            random_case(seed)
        check = fold_score(
            check,
            calculate_score(instructions, values))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
