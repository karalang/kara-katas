# LeetCode #3137 -- the ★ arm's mirror: n / k blocks less the count of
# the most frequent block, the blocks tallied in a dict.


def minimum_operations_to_make_k_periodic(word, k):
    blocks = len(word) // k
    counts = {}
    for b in range(blocks):
        piece = word[b * k:(b + 1) * k]
        counts[piece] = counts.get(piece, 0) + 1
    return blocks - max(counts.values())


seed = 3137


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def word(blocks, k, kinds, letters):
    pool = ["".join(chr(97 + next_random() % letters) for _ in range(k)) for _ in range(kinds)]
    return "".join(pool[next_random() % kinds] for _ in range(blocks))


def main():
    ks = [1, 2, 4, 5, 8, 10, 16, 20, 25, 40, 50, 100]
    words = [word(100000 // k, k, 20, 3) for k in ks]
    check = 0
    for _ in range(120):
        for w, k in zip(words, ks):
            check = (check * 31 + minimum_operations_to_make_k_periodic(w, k)) % 1000000007
    print(f"12 words of 100000 letters, 120 rounds: checksum {check}")


main()
