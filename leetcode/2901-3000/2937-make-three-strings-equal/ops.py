# LeetCode #2937: Make Three Strings Equal -- mirror of ops.kara (★): the
# longest common prefix walked letter by letter; every other letter is
# deleted, and with none shared there is no way.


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


def random_letters(n, kinds):
    return "".join("abcde"[next_random() % kinds] for _ in range(n))


def main():
    a = find_minimum_operations("abc", "abb", "ab")
    b = find_minimum_operations("dac", "bac", "cbac")
    print(f"{a} {b}")
    same = "xyz" * 33 + "q"
    last = "xyz" * 33 + "r"
    print(f"{find_minimum_operations(same, same, same)} {find_minimum_operations(same, same, last)}")
    none = 0
    total = 0
    check = 0
    for _ in range(30000):
        kinds = 1 + next_random() % 3
        lengths = [1 + next_random() % 100 for _ in range(3)]
        shared = next_random() % (min(lengths) + 1)
        prefix = random_letters(shared, kinds)
        s = [prefix + random_letters(n - shared, kinds) for n in lengths]
        ops = find_minimum_operations(s[0], s[1], s[2])
        if ops < 0:
            none += 1
        else:
            total += ops
        check = (check * 31 + ops + 1) % 1000000007
    print(f"30000 random triples: {none} with no way, {total} operations, checksum {check}")


main()
