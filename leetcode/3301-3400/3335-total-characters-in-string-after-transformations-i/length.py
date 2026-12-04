# LeetCode #3335 -- the ★ arm in Python: a count for each letter, moved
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
    examples = [("abcyy", 2), ("azbk", 1), ("z", 1), ("a", 25), ("a", 26)]
    print("[" + ", ".join(str(length_after_transformations(s, t)) for s, t in examples) + "]")
    seed = [3335]
    big = ["z" * 100000, random_word(seed, 100000, 0)]
    print("[" + ", ".join(str(length_after_transformations(s, 100000)) for s in big) + "]")
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 20
        low = next_random(seed) % 26
        s = random_word(seed, n, low)
        t = 1 + next_random(seed) % 200
        length = length_after_transformations(s, t)
        total += length
        check = (check * 31 + length) % 1000000007
    print(f"2000 random words: sum {total}, checksum {check}")


main()
