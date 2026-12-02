# LeetCode #2550: Count Collisions of Monkeys on a Polygon -- Python
# mirror of the ★ arm (monkeys.kara): 2^n - 2 by square-and-multiply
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
    a = next_random()
    return a * 32768 + next_random()


for n in [3, 4, 5, 30, 64, 100000]:
    print(f"n = {n} -> {monkey_move(n)}")
for count, most in [(2000, 10000), (20, 1000000)]:
    total = 0
    check = 0
    for _ in range(count):
        n = wide_random() % (most - 2) + 3
        answer = monkey_move(n)
        total += answer
        check = (check * 31 + answer) % 1000000007
    print(f"{count} n to {most}: total {total}, checksum {check}")
