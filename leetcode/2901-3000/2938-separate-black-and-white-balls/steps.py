# LeetCode #2938: Separate Black and White Balls -- mirror of steps.kara
# (★): walking the row, each white ball adds the black balls seen so far.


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
    print(f"{minimum_steps('101')} {minimum_steps('100')} {minimum_steps('0111')}")
    halves = "1" * 50000 + "0" * 50000
    alternating = "10" * 50000
    print(f"{minimum_steps(halves)} {minimum_steps(alternating)}")
    zero = 0
    check = 0
    for c in range(20003):
        n = 1 + next_random() % 100 if c < 20000 else 100000
        chance = next_random() % 101
        s = "".join("1" if next_random() % 100 < chance else "0" for _ in range(n))
        steps = minimum_steps(s)
        if steps == 0:
            zero += 1
        check = (check * 31 + steps) % 1000000007
    print(f"20003 random rows: {zero} already apart, checksum {check}")


main()
