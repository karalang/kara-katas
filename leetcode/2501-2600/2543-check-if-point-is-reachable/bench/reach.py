# LeetCode #2543: Check if Point Is Reachable -- Python twin of
# bench/reach.kara: the ★ arm, the gcd by Euclid and one bit set.


def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def is_reachable(x, y):
    return bin(gcd(x, y)).count("1") == 1


seed = 2543


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    x = next_random()
    return x * 32768 + next_random()


points = []
for _ in range(1000000):
    x = wide_random() % 1000000000 + 1
    y = wide_random() % 1000000000 + 1
    points.append((x, y))
n = len(points)
check = 0
for p in range(10):
    start = check % n
    for i in range(n):
        x, y = points[(start + i) % n]
        r = 1 if is_reachable(x, y) else 0
        check = (check * 3 + r + p) % 1000000007
print(f"10 passes over 1000000 points: checksum {check}")
