# LeetCode #3045 -- the bench twin of pairs.py.


def count_prefix_suffix_pairs(words):
    nodes = [[{}, 0]]
    count = 0
    for w in words:
        n = len(w)
        at = 0
        for k in range(n):
            key = (w[k], w[n - 1 - k])
            child = nodes[at][0].get(key)
            if child is None:
                nodes.append([{}, 0])
                child = len(nodes) - 1
                nodes[at][0][key] = child
            at = child
            count += nodes[at][1]
        nodes[at][1] += 1
    return count


seed = 3045


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, size, rounds = 10, 50000, 3
    cases = []
    for _ in range(count):
        words = []
        for _ in range(size):
            length = 1 + nr() % 10
            words.append("".join("b" if nr() % 4 == 0 else "a" for _ in range(length)))
        cases.append(words)
    check = 0
    for rnd in range(rounds):
        for words in cases:
            check = (check * 31 + count_prefix_suffix_pairs(words) + rnd) % 1000000007
    print(f"{count} lists of {size} words, {rounds} rounds: checksum {check}")


main()
