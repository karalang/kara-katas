# LeetCode #3352 -- the bench in Python, the ★ arm: the operations each count of
# 1 bits needs to reach 1, a table of binomials by Pascal's rule, and a
# walk along the bits of s: at each 1, a 0 put there instead leaves the
# rest free, and C(rest, c - ones) numbers below n have c ones that way.
# A count c is good when it reaches 1 in fewer than k operations.

MOD = 1000000007


def count_k_reducible_numbers(s, k):
    bits = s.encode()
    n = len(bits)
    steps = [0] * (n + 1)
    for c in range(2, n + 1):
        steps[c] = steps[bin(c).count("1")] + 1
    choose = [[0] * (n + 1) for _ in range(n + 1)]
    for r in range(n + 1):
        choose[r][0] = 1
        for j in range(1, r + 1):
            choose[r][j] = (choose[r - 1][j - 1] + choose[r - 1][j]) % MOD
    answer = 0
    ones = 0
    for i in range(n):
        if bits[i] == ord("1"):
            rest = n - 1 - i
            for c in range(max(ones, 1), n + 1):
                if steps[c] < k and c - ones <= rest:
                    answer = (answer + choose[rest][c - ones]) % MOD
            ones += 1
    return answer


# ---- the bench ----------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 80 strings of 800 digits, the constraints' most, all drawn before any
    # is answered: a 1 and then random digits, with k from 1 to 5 by turns
    seed = [3352]
    cases = []
    for i in range(80):
        digits = ["1"]
        for _ in range(1, 800):
            digits.append("1" if next_random(seed) % 2 == 1 else "0")
        cases.append(("".join(digits), 1 + i % 5))
    total = 0
    check = 0
    for s, k in cases:
        got = count_k_reducible_numbers(s, k)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"{len(cases)} strings of 800 digits: sum {total}, checksum {check}")


main()
