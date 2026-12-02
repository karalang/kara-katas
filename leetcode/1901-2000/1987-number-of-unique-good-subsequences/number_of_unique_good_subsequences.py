# LeetCode #1987: Number of Unique Good Subsequences -- the ★ arm in Python

MOD = 1000000007


def number_of_unique_good_subsequences(binary):
    # the distinct good subsequences, those that start with a 1, counted
    # by their last digit; "0" itself counted apart
    ends0 = 0
    ends1 = 0
    has_zero = 0
    for c in binary:
        if c == "1":
            ends1 = (ends0 + ends1 + 1) % MOD
        else:
            ends0 = (ends0 + ends1) % MOD
            has_zero = 1
    return (ends0 + ends1 + has_zero) % MOD


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_binary(n, ones):
    return "".join("1" if next_random() % 8 < ones else "0" for _ in range(n))


def main():
    global seed
    f = number_of_unique_good_subsequences
    print(f"{f('001')} {f('11')} {f('101')}")
    edges = [f("0"), f("1"), f("000"), f("111"), f("10"), f("01")]
    print(" ".join(str(e) for e in edges))
    seed = 1987
    most = [f("1" * 100000), f("0" * 100000), f("10" * 50000), f(random_binary(100000, 4))]
    print(f"the most: {' '.join(str(e) for e in most)}")
    check = 0
    just_one = 0
    for _ in range(3000):
        n = 1 + next_random() % 12
        ones = 1 + next_random() % 7
        got = f(random_binary(n, ones))
        if got == 1:
            just_one += 1
        check = (check * 31 + got) % 1000000007
    print(f"3000 random cases: {just_one} answering 1, checksum {check}")


main()
