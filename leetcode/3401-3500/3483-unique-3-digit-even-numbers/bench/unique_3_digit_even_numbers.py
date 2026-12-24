#!/usr/bin/env python3
# LeetCode #3483 bench -- Python: the star arm (a
# frequency table over digit values, borrowed from
# and restored as the hundreds 1..9, tens 0..9 and
# even units digits are chosen) on 80000 random digit
# arrays of length 10 from the LCG, each digit 0..9.
# The checksum folds in each answer.


def total_numbers(digits):
    freq = [0] * 10
    for d in digits:
        freq[d] += 1
    ans = 0
    for h in range(1, 10):
        if freq[h] > 0:
            freq[h] -= 1
            for t in range(10):
                if freq[t] > 0:
                    freq[t] -= 1
                    for u in range(0, 10, 2):
                        if freq[u] > 0:
                            ans += 1
                    freq[t] += 1
            freq[h] += 1
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3483
    check = 0
    for _case in range(80000):
        digits = []
        for _i in range(10):
            seed, r = next_random(seed)
            digits.append(r % 10)
        check = (check * 131 + total_numbers(digits)) % 1000000007
    print(f"80000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
