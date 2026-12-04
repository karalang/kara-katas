# LeetCode #3335 -- the bench, in Python, the same as length.kara: a count for each letter, moved
# on one transformation at a time, the `z`s becoming `a`s and `b`s; the
# length the sum of the counts.

MOD = 1000000007


def length_after_transformations(s, t):
    count = [0] * 26
    for b in s.encode():
        count[b - 97] += 1
    for _ in range(t):
        nxt = [0] * 26
        for c in range(25):
            nxt[c + 1] = count[c]
        nxt[0] = count[25]
        nxt[1] = (nxt[1] + count[25]) % MOD
        count = nxt
    total = 0
    for c in count:
        total = (total + c) % MOD
    return total


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_word(seed, n, low):
    letters = "abcdefghijklmnopqrstuvwxyz"
    parts = []
    for _ in range(n):
        at = low + next_random(seed) % (26 - low)
        parts.append(letters[at])
    return "".join(parts)


def main():
    # 54 words of 100000 letters with 100000 transformations, the
    # constraints' most, all drawn before any is answered, each from a
    # low letter of `a` to `y` to `z`
    seed = [3335]
    words = []
    for _ in range(54):
        low = next_random(seed) % 25
        words.append(random_word(seed, 100000, low))
    total = 0
    check = 0
    for s in words:
        length = length_after_transformations(s, 100000)
        total += length
        check = (check * 31 + length) % 1000000007
    print(f"{len(words)} words of 100000 letters: sum {total}, checksum {check}")


main()
