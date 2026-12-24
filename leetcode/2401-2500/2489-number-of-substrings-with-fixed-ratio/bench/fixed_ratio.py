#!/usr/bin/env python3
# LeetCode #2489 bench -- Python: the star arm (prefix
# balance counted in a dict) on 400 random cases from the
# LCG: 1..10000 bits each, then a ratio from the five-pair
# table.


def fixed_ratio(s, num1, num2):
    seen = {0: 1}
    balance = 0
    count = 0
    for ch in s:
        balance += num2 if ch == "0" else -num1
        count += seen.get(balance, 0)
        seen[balance] = seen.get(balance, 0) + 1
    return count


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    ratios = [(1, 1), (1, 2), (2, 1), (2, 3), (3, 2)]
    seed = 2489
    check = 0
    for _ in range(400):
        seed, r = next_random(seed)
        n = 1 + r % 10000
        chars = []
        for _ in range(n):
            seed, r = next_random(seed)
            chars.append(str(r % 2))
        seed, r = next_random(seed)
        num1, num2 = ratios[r % 5]
        got = fixed_ratio("".join(chars), num1, num2)
        check = (check * 131 + got) % 1000000007
    print(f"400 random cases: checksum {check}")


if __name__ == "__main__":
    main()
