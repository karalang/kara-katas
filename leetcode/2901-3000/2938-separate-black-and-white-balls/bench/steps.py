# LeetCode #2938 bench -- mirror of steps.kara: walking the row, each
# white ball adds the black balls seen so far.


def minimum_steps(s):
    black = 0
    steps = 0
    for c in s:
        if c == "1":
            black += 1
        else:
            steps += black
    return steps


seed = 2938


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, rounds = 40, 30
    cases = []
    for _ in range(count):
        chance = 1 + next_random() % 99
        cases.append("".join("1" if next_random() % 100 < chance else "0" for _ in range(100000)))
    check = 0
    for rnd in range(rounds):
        for s in cases:
            check = (check * 31 + minimum_steps(s) + rnd) % 1000000007
    print(f"{count} rows of 100000, {rounds} rounds: checksum {check}")


main()
