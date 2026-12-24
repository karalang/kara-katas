#!/usr/bin/env python3
# LeetCode #3457: Eat Pizzas! --
# Python mirror of the star arm: sort once, then the odd
# days gain the (d + 1) / 2 heaviest pizzas and the even
# days gain every second pizza below the one spent above
# the first even gain.


def max_weight(pizzas):
    p = sorted(pizzas, reverse=True)
    days = len(p) // 4
    odd = (days + 1) // 2
    even = days // 2
    return sum(p[:odd]) + sum(p[odd + 1:odd + 1 + 2 * even:2])


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_pizzas(seed, n):
    pizzas = []
    for _ in range(n):
        seed, r = next_random(seed)
        pizzas.append(1 + r % 100)
    return seed, pizzas


def main():
    shown = [
        max_weight([1, 2, 3, 4, 5, 6, 7, 8]),
        max_weight([2, 1, 1, 1, 1, 1, 1, 1]),
        max_weight([10, 20, 30, 40]),
        max_weight([5, 5, 5, 5]),
        max_weight([1, 100, 2, 3]),
        max_weight([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]),
        max_weight([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]),
        max_weight([7, 7, 7, 7, 7, 7, 7, 7]),
        max_weight([100000, 99999, 1, 1, 1, 1, 1, 1]),
        max_weight([8, 7, 6, 5, 4, 3, 2, 1]),
        max_weight([3, 1, 4, 1, 5, 9, 2, 6]),
        max_weight([1, 1, 1, 100000]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: the constraint-maximum 200000 pizzas,
    # weights 1..100000 each twice.
    big = [1 + i % 100000 for i in range(200000)]
    print(f"big case: {max_weight(big)}")
    # 2000 random cases: 1..3 days (4, 8 or 12 pizzas),
    # weights in 1..100.
    seed = 3457
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        days = 1 + r % 3
        seed, pizzas = random_pizzas(seed, 4 * days)
        check = fold_check(check, max_weight(pizzas))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
