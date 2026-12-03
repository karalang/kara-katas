# LeetCode #3222 -- the turn-counting arm in Python, mirrored line for line.


def losing_player(x, y):
    turns = min(x, y // 4)
    return "Alice" if turns % 2 == 1 else "Bob"


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    cases = [(2, 7), (4, 11), (1, 3), (1, 4), (100, 7), (100, 100)]
    answers = [losing_player(x, y) for x, y in cases]
    print("[" + ", ".join(answers) + "]")
    alice = 0
    check = 0
    for x in range(1, 101):
        for y in range(1, 101):
            won = losing_player(x, y) == "Alice"
            if won:
                alice += 1
            check = (check * 3 + (1 if won else 2)) % 1000000007
    print(f"x and y of 1 to 100: Alice wins {alice} of 10000, checksum {check}")
    seed = [3222]
    total = 0
    mixed = 0
    for _ in range(3000):
        x = 1 + next_random(seed) % 100
        y = 1 + next_random(seed) % 100
        winner = losing_player(x, y)
        total += len(winner)
        mixed = (mixed * 31 + len(winner) * x + y) % 1000000007
    print(f"3000 random games: name length sum {total}, checksum {mixed}")


main()
