# LeetCode #1987 bench: ten strings of 10^5 binary digits, a 1 with
# chance 1 to 7 in 8, drawn once; then 500 calls of the ★ arm, each on
# the string the checksum so far picks.

MOD = 1000000007


def number_of_unique_good_subsequences(binary):
    # the distinct good subsequences, those that start with a 1, counted
    # by their last digit: a 1 extends every one of them and starts the
    # lone "1", which makes all that end in 1 now, as each that ended in 1
    # before is one of those extended; a 0 does the same for those that
    # end in 0, and starts nothing. "0" itself is counted apart, once if
    # any 0 is in the string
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


seed = 1987


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


strings = []
for _ in range(10):
    ones = 1 + next_random() % 7
    strings.append("".join("1" if next_random() % 8 < ones else "0" for _ in range(100000)))
check = 0
for _ in range(500):
    check = (check * 31 + number_of_unique_good_subsequences(strings[check % 10])) % 1000000007
print(f"500 calls: checksum {check}")
