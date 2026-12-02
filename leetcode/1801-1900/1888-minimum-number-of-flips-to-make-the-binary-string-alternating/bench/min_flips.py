# LeetCode #1888: Minimum Number of Flips to Make the Binary String
# Alternating -- the bench in Python: the same ★ algorithm and workload as
# min_flips.kara.


def min_flips(s):
    n = len(s)
    b = s.encode()
    best = n
    diff = 0
    for i in range(2 * n):
        if b[i % n] - 48 != i % 2:
            diff += 1
        if i >= n:
            if b[(i - n) % n] - 48 != (i - n) % 2:
                diff -= 1
        if i >= n - 1:
            best = min(best, diff, n - diff)
    return best


seed = 1888


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    cases = []
    for c in range(20):
        n = 100000 - c % 2
        cases.append("".join("0" if next_random() % 2 == 0 else "1" for _ in range(n)))
    check = 0
    for call in range(200):
        s = cases[(check * 7 + call) % 20]
        check = (check * 31 + min_flips(s)) % 1000000007
    print(f"200 calls: checksum {check}")


main()
