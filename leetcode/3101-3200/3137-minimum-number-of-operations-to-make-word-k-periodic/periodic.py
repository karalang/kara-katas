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
    print(f"{minimum_operations_to_make_k_periodic('leetcodeleet', 4)} {minimum_operations_to_make_k_periodic('leetcoleet', 2)}")
    w1 = word(100000, 1, 26, 26)
    w100 = word(1000, 100, 7, 2)
    w50000 = word(2, 50000, 2, 26)
    print(f"{minimum_operations_to_make_k_periodic(w1, 1)} {minimum_operations_to_make_k_periodic(w100, 100)} {minimum_operations_to_make_k_periodic(w50000, 50000)}")
    total = 0
    check = 0
    for _ in range(2000):
        blocks = 1 + next_random() % 8
        k = 1 + next_random() % 5
        kinds = 1 + next_random() % 4
        letters = 1 + next_random() % 3
        w = word(blocks, k, kinds, letters)
        ops = minimum_operations_to_make_k_periodic(w, k)
        total += ops
        check = (check * 31 + ops) % 1000000007
    print(f"2000 random words: operations sum {total}, checksum {check}")


main()
