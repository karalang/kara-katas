# LeetCode #3337 -- the bench, in Python, the same as length.kara: one transformation as a 26 by
# 26 matrix, a 1 under each letter a letter becomes; its power `t` by
# squaring; each row's sum the length that letter grows to.

MOD = 1000000007


def multiply(x, y):
    out = [[0] * 26 for _ in range(26)]
    for i in range(26):
        for k in range(26):
            if x[i][k] != 0:
                for j in range(26):
                    out[i][j] = (out[i][j] + x[i][k] * y[k][j]) % MOD
    return out


def length_after_transformations(s, t, nums):
    step = [[0] * 26 for _ in range(26)]
    for c in range(26):
        for j in range(1, nums[c] + 1):
            step[c][(c + j) % 26] = 1
    power = [[1 if i == j else 0 for j in range(26)] for i in range(26)]
    left = t
    while left > 0:
        if left % 2 == 1:
            power = multiply(power, step)
        step = multiply(step, step)
        left //= 2
    grown = []
    for row in power:
        total = 0
        for x in row:
            total = (total + x) % MOD
        grown.append(total)
    total = 0
    for b in s.encode():
        total = (total + grown[b - 97]) % MOD
    return total


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_word(seed, n):
    letters = "abcdefghijklmnopqrstuvwxyz"
    return "".join(letters[next_random(seed) % 26] for _ in range(n))


def main():
    # 56 words of 100000 letters, the constraints' most, each with `nums`
    # from 1 to 25 and 1 to a billion transformations, all drawn before
    # any is answered
    seed = [3337]
    cases = []
    for _ in range(56):
        s = random_word(seed, 100000)
        nums = [1 + next_random(seed) % 25 for _ in range(26)]
        t = 1 + (next_random(seed) * 32768 + next_random(seed)) % 1000000000
        cases.append((s, t, nums))
    total = 0
    check = 0
    for s, t, nums in cases:
        length = length_after_transformations(s, t, nums)
        total += length
        check = (check * 31 + length) % 1000000007
    print(f"{len(cases)} words of 100000 letters: sum {total}, checksum {check}")


main()
