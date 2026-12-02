# LeetCode #3042: Count Prefix and Suffix Pairs I -- the bench twin of
# pairs.kara: every pair i < j tried, counted when words[i] both starts
# and ends words[j].


def count_prefix_suffix_pairs(words):
    count = 0
    for j in range(len(words)):
        for i in range(j):
            if words[j].startswith(words[i]) and words[j].endswith(words[i]):
                count += 1
    return count


def main():
    count, size, rounds = 4000, 50, 25
    seed = 3042

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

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
