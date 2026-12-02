# LeetCode #3045 -- the ★ arm's mirror: a trie stepped by pairs of
# letters, the k-th from the front and the k-th from the back.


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
    ex = count_prefix_suffix_pairs
    print(f"{ex(['a', 'aba', 'ababa', 'aa'])} {ex(['pa', 'papa', 'ma', 'mama'])} {ex(['abab', 'ab'])}")
    same = ["a"] * 100000
    runs = ["ab" * (1 + i % 5) for i in range(50000)]
    print(f"{ex(same)} {ex(runs)}")
    alphabet = "abc"
    total = 0
    check = 0
    for _ in range(20000):
        letters = [1, 2, 3][nr() % 3]
        longest = [2, 5, 10][nr() % 3]
        n = 1 + nr() % 50
        words = []
        for _ in range(n):
            length = 1 + nr() % longest
            words.append("".join(alphabet[nr() % letters] for _ in range(length)))
        pairs = ex(words)
        total += pairs
        check = (check * 31 + pairs) % 1000000007
    print(f"20000 random lists: {total} pairs, checksum {check}")


main()
