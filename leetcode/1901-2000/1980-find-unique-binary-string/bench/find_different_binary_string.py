# LeetCode #1980 bench: ten lists of 16 different strings of 16 random
# bits drawn once; then 5 * 10^6 calls of the ★ arm, each on the list the
# checksum so far picks, the answer read as a number into the checksum.


def find_different_binary_string(nums):
    # Cantor's diagonal: the answer's `i`-th bit is the opposite of the
    # `i`-th string's `i`-th bit, so it differs from every string in one
    # place at least
    return "".join("1" if nums[i][i] == "0" else "0" for i in range(len(nums)))


seed = 1980


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


lists = []
for _ in range(10):
    seen = set()
    lst = []
    while len(lst) < 16:
        s = "".join("1" if next_random() % 2 == 1 else "0" for _ in range(16))
        if s not in seen:
            seen.add(s)
            lst.append(s)
    lists.append(lst)
check = 0
for _ in range(5000000):
    answer = find_different_binary_string(lists[check % 10])
    value = 0
    for c in answer:
        value = value * 2 + (ord(c) - 48)
    check = (check * 31 + value) % 1000000007
print(f"5000000 calls: checksum {check}")
