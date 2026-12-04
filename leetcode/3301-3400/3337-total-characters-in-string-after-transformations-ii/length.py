# LeetCode #3337 -- the ★ arm in Python: one transformation as a 26 by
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


def show(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


def main():
    ones = [1] * 26
    ones[25] = 2
    examples = [
        ("abcyy", 2, ones),
        ("azbk", 1, [2] * 26),
        ("a", 1000000000, [1] * 26),
        ("z", 1, [25] * 26),
        ("q", 30, [25] * 26),
    ]
    print(show([length_after_transformations(s, t, nums) for s, t, nums in examples]))
    seed = [3337]
    s = random_word(seed, 100000)
    random_nums = [1 + next_random(seed) % 25 for _ in range(26)]
    print(show([length_after_transformations(s, 1000000000, [25] * 26), length_after_transformations(s, 1000000000, random_nums)]))
    total = 0
    check = 0
    for _ in range(100):
        n = 1 + next_random(seed) % 20
        word = random_word(seed, n)
        top = 1 + next_random(seed) % 25
        nums = [1 + next_random(seed) % top for _ in range(26)]
        t = 1 + (next_random(seed) * 32768 + next_random(seed)) % 1000000000
        length = length_after_transformations(word, t, nums)
        total += length
        check = (check * 31 + length) % 1000000007
    print(f"100 random words: sum {total}, checksum {check}")


main()
