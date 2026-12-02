# LeetCode #3014 -- the ★ arm's mirror: the i-th distinct letter, from
# 0, costs i // 8 + 1 pushes.


def minimum_pushes(word):
    return sum(i // 8 + 1 for i in range(len(word)))


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    first = minimum_pushes("abcde")
    second = minimum_pushes("xycdefghij")
    print(f"{first} {second}")
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    cuts = [minimum_pushes(alphabet[:n]) for n in [1, 8, 9, 26]]
    print("[" + ", ".join(str(c) for c in cuts) + "]")
    seed = 3014
    total = 0
    check = 0
    for _ in range(20000):
        letters = list(alphabet)
        for i in range(25, 0, -1):
            seed, r = next_random(seed)
            j = r % (i + 1)
            letters[i], letters[j] = letters[j], letters[i]
        seed, r = next_random(seed)
        n = 1 + r % 26
        word = "".join(letters[:n])
        pushes = minimum_pushes(word)
        total += pushes
        check = (check * 31 + pushes) % 1000000007
    print(f"20000 random words: {total} pushes, checksum {check}")


main()
