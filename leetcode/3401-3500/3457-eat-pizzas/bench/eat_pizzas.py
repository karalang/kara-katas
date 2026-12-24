#!/usr/bin/env python3
# LeetCode #3457 bench -- Python: the star arm (sort once,
# odd days gain the heaviest (d + 1) / 2 pizzas, even days
# gain every second pizza below the spent one) on 100
# random arrays from the LCG: 200000 pizzas each (the
# constraint maximum), weights in 1..100000. The checksum
# folds in each answer.


def max_weight(pizzas):
    p = sorted(pizzas, reverse=True)
    days = len(p) // 4
    odd = (days + 1) // 2
    even = days // 2
    return sum(p[:odd]) + sum(p[odd + 1:odd + 1 + 2 * even:2])


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3457
    check = 0
    for _ in range(100):
        pizzas = []
        for _i in range(200000):
            seed, r = next_random(seed)
            pizzas.append(1 + r % 100000)
        check = (check * 131 + max_weight(pizzas)) % 1000000007
    print(f"100 random cases: checksum {check}")


if __name__ == "__main__":
    main()
