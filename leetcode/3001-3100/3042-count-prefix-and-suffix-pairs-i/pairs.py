# LeetCode #3042: Count Prefix and Suffix Pairs I -- the Python mirror
# of pairs.kara: every pair i < j tried, counted when words[i] both
# starts and ends words[j].


def count_prefix_suffix_pairs(words):
    count = 0
    for j in range(len(words)):
        for i in range(j):
            if words[j].startswith(words[i]) and words[j].endswith(words[i]):
                count += 1
    return count


def main():
    ex = count_prefix_suffix_pairs
    print(f"{ex(['a', 'aba', 'ababa', 'aa'])} {ex(['pa', 'papa', 'ma', 'mama'])} {ex(['abab', 'ab'])}")
    runs = ["a" * (1 + i % 10) for i in range(50)]
    seed = 3042

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    ab = ["".join("a" if nr() % 2 == 0 else "b" for _ in range(10)) for _ in range(50)]
    print(f"{count_prefix_suffix_pairs(runs)} {count_prefix_suffix_pairs(ab)}")
    alphabet = "abc"
    total = check = 0
    for _ in range(20000):
        letters = [1, 2, 3][nr() % 3]
        longest = [2, 5, 10][nr() % 3]
        n = 1 + nr() % 50
        words = []
        for _ in range(n):
            length = 1 + nr() % longest
            words.append("".join(alphabet[nr() % letters] for _ in range(length)))
        pairs = count_prefix_suffix_pairs(words)
        total += pairs
        check = (check * 31 + pairs) % 1000000007
    print(f"20000 random lists: {total} pairs, checksum {check}")


main()
