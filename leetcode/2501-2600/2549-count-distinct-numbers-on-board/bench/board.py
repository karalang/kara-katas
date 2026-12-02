# LeetCode #2549: Count Distinct Numbers on Board -- Python twin of
# bench/board.kara: the ★ arm, n - 1 numbers except a lone 1.


def distinct_integers(n):
    return 1 if n == 1 else n - 1


seed = 2549


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    x = next_random()
    return x * 32768 + next_random()


numbers = [next_random() % 100 + 1 for _ in range(1000000)]
n = len(numbers)
check = 0
for p in range(10):
    start = check % n
    for i in range(n):
        a = distinct_integers(numbers[(start + i) % n])
        check = (check * 31 + a + 100 + p) % 1000000007
print(f"10 passes over 1000000 values of n: checksum {check}")
