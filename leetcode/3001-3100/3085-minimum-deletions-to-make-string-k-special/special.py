# LeetCode #3085 -- the ★ arm's mirror: each present count tried as the
# floor; fewer copies go whole, more than floor + k are cut to it.


def minimum_deletions(word, k):
    counts = [0] * 26
    for ch in word:
        counts[ord(ch) - ord("a")] += 1
    best = len(word)
    for floor in counts:
        if floor == 0:
            continue
        deleted = 0
        for f in counts:
            if f < floor:
                deleted += f
            elif f > floor + k:
                deleted += f - floor - k
        best = min(best, deleted)
    return best


def main():
    print(f"{minimum_deletions('aabcaba', 0)} {minimum_deletions('dabdcbdcdcd', 2)} {minimum_deletions('aaabaaa', 2)}")
    letters = "abcdefghijklmnopqrstuvwxyz"
    long = "".join(letters[i] * (1000 * (i + 1)) for i in range(26))
    print(f"{minimum_deletions(long, 0)} {minimum_deletions(long, 5000)}")
    seed = 3085

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    total = 0
    check = 0
    for _ in range(20000):
        size = [2, 5, 26][nr() % 3]
        n = 1 + nr() % 60
        s = "".join(letters[nr() % size] for _ in range(n))
        k = nr() % 6
        deletions = minimum_deletions(s, k)
        total += deletions
        check = (check * 31 + deletions) % 1000000007
    print(f"20000 random strings: deletions sum {total}, checksum {check}")


main()
