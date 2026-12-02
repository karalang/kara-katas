# LeetCode #3085 bench -- the ★ arm's mirror: each present count tried as
# the floor; fewer copies go whole, more than floor + k are cut to it.


def minimum_deletions(word, k):
    counts = [0] * 26
    for b in word.encode():
        counts[b - 97] += 1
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
    count, size, rounds = 8, 500000, 12
    letters = "abcdefghijklmnopqrstuvwxyz"
    seed = 3085

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for _ in range(count):
        chars = []
        for _ in range(size):
            a = nr() % 26
            b = nr() % 26
            chars.append(letters[min(a, b)])
        cases.append("".join(chars))
    check = 0
    for rnd in range(rounds):
        for i, s in enumerate(cases):
            k = (i * 1000 + rnd * 7919) % 50000
            check = (check * 31 + minimum_deletions(s, k)) % 1000000007
    print(f"{count} strings of {size} letters, {rounds} rounds: checksum {check}")


main()
