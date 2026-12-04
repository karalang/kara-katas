# LeetCode #3352 -- the ★ arm in Python: the operations each count of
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


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_bits(seed, length):
    # a 1 first, as s has no leading zeros, then random digits
    digits = ["1"]
    for _ in range(1, length):
        digits.append("1" if next_random(seed) % 2 == 1 else "0")
    return "".join(digits)


def main():
    # LeetCode's three examples and three more: 2 with k 1, 5 with k 1,
    # and 127 with k 2
    examples = [("111", 1), ("1000", 2), ("1", 3), ("10", 1), ("101", 1), ("1111111", 2)]
    answers = [count_k_reducible_numbers(s, k) for s, k in examples]
    print(f"[{', '.join(str(a) for a in answers)}]")
    # 800 digits, the constraints' most: all 1s with k from 1 to 5, a 1
    # and 799 zeros with k from 1 to 3, and four at random with k 1 to 4
    seed = [3352]
    ones = "1" * 800
    power = "1" + "0" * 799
    big = [count_k_reducible_numbers(ones, k) for k in range(1, 6)]
    big += [count_k_reducible_numbers(power, k) for k in range(1, 4)]
    for k in range(1, 5):
        big.append(count_k_reducible_numbers(random_bits(seed, 800), k))
    print(f"[{', '.join(str(a) for a in big)}]")
    # 2000 random strings of 1 to 60 digits, k from 1 to 5
    total = 0
    check = 0
    for _ in range(2000):
        length = 1 + next_random(seed) % 60
        k = 1 + next_random(seed) % 5
        s = random_bits(seed, length)
        got = count_k_reducible_numbers(s, k)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"2000 random strings: sum {total}, checksum {check}")


main()
