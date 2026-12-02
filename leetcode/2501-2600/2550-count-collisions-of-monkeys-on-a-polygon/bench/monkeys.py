# LeetCode #2550: Count Collisions of Monkeys on a Polygon -- Python
# twin of bench/monkeys.kara, the ★ arm: 2^n - 2 by square-and-multiply
# modulo 10^9 + 7.

MOD = 1000000007


def monkey_move(n):
    power = 1
    base = 2
    e = n
    while e > 0:
        if e % 2 == 1:
            power = power * base % MOD
        base = base * base % MOD
        e //= 2
    return (power - 2 + MOD) % MOD


seed = 2550


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    x = next_random()
    return x * 32768 + next_random()


values = [wide_random() % 999999998 + 3 for _ in range(100000)]
n = len(values)
check = 0
for p in range(10):
    start = check % n
    for i in range(n):
        a = monkey_move(values[(start + i) % n])
        check = (check * 31 + a + 100 + p) % 1000000007
print(f"10 passes over 100000 values of n: checksum {check}")
