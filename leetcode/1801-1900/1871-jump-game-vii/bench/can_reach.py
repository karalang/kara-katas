# LeetCode #1871: Jump Game VII -- the bench in Python: the same ★
# algorithm and workload as can_reach.kara.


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


seed = 1871


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    strings = []
    for _ in range(200):
        lean = 5 + next_random() % 5
        strings.append("0" + "".join("0" if next_random() % 10 < lean else "1" for _ in range(1, 10000)))
    check = 0
    for call in range(10000):
        r = check * 7 + call
        min_jump = 1 + r % 5
        max_jump = min_jump + r // 5 % 10
        yes = can_reach(strings[r % 200], min_jump, max_jump)
        check = (check * 31 + (2 if yes else 1)) % 1000000007
    print(f"10000 calls: checksum {check}")


main()
