# LeetCode #1871: Jump Game VII -- the ★ arm in Python


def can_reach(s, min_jump, max_jump):
    n = len(s)
    reach = [False] * n
    reach[0] = True
    open_ = 0
    for i in range(1, n):
        if i >= min_jump and reach[i - min_jump]:
            open_ += 1
        if i > max_jump and reach[i - max_jump - 1]:
            open_ -= 1
        reach[i] = open_ > 0 and s[i] == "0"
    return reach[n - 1]


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def t(b):
    return "true" if b else "false"


def main():
    global seed
    print(f"{t(can_reach('011010', 2, 3))} {t(can_reach('01101110', 2, 3))}")
    print(" ".join(t(x) for x in [can_reach("00", 1, 1), can_reach("01", 1, 1), can_reach("01110", 4, 4), can_reach("0111110", 2, 4), can_reach("0010", 3, 3)]))
    zeros = "0" * 100000
    wall = "0" + "1" * 99998 + "0"
    thirds = "".join("0" if i % 3 == 0 else "1" for i in range(100000))
    print(f"the most: {t(can_reach(zeros, 1, 1))} {t(can_reach(wall, 99999, 99999))} {t(can_reach(thirds, 2, 2))}")
    seed = 1871
    yes = 0
    check = 0
    for _ in range(3000):
        n = 2 + next_random() % 19
        lean = 1 + next_random() % 9
        s = "0" + "".join("0" if next_random() % 10 < lean else "1" for _ in range(1, n))
        min_jump = 1 + next_random() % (n - 1)
        max_jump = min_jump + next_random() % (n - min_jump)
        got = can_reach(s, min_jump, max_jump)
        if got:
            yes += 1
        check = (check * 31 + (2 if got else 1)) % 1000000007
    print(f"3000 random cases: {yes} reach the end, checksum {check}")


if __name__ == "__main__":
    main()
