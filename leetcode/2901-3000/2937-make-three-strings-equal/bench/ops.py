# LeetCode #2937 bench -- mirror of ops.kara: the longest common prefix
# walked letter by letter.


def find_minimum_operations(s1, s2, s3):
    shortest = min(len(s1), len(s2), len(s3))
    common = 0
    while common < shortest and s1[common] == s2[common] and s2[common] == s3[common]:
        common += 1
    if common == 0:
        return -1
    return len(s1) + len(s2) + len(s3) - 3 * common


seed = 2937


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_letters(n):
    return "".join("a" if next_random() % 2 == 0 else "b" for _ in range(n))


def main():
    count, rounds = 20000, 100
    cases = []
    for _ in range(count):
        lengths = [1 + next_random() % 100 for _ in range(3)]
        shared = max(min(lengths) - next_random() % 3, 0)
        prefix = random_letters(shared)
        cases.append([prefix + random_letters(n - shared) for n in lengths])
    check = 0
    for rnd in range(rounds):
        for s in cases:
            check = (check * 31 + find_minimum_operations(s[0], s[1], s[2]) + 1 + rnd) % 1000000007
    print(f"{count} triples, {rounds} rounds: checksum {check}")


main()
