# LeetCode #1941: Check if All Characters Have Equal Number of Occurrences -- the bench in Python


def are_occurrences_equal(s):
    counts = [0] * 26
    for b in s:
        counts[b - 97] += 1
    seen = 0
    for c in counts:
        if c == 0:
            continue
        if seen != 0 and c != seen:
            return False
        seen = c
    return True


seed = 1941


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


strings = []
for i in range(5):
    k = 2 + 5 * i
    chars = []
    for _ in range(1000 // k):
        for c in range(k):
            chars.append(97 + c)
    for j in range(len(chars) - 1, 0, -1):
        r = next_random() % (j + 1)
        chars[j], chars[r] = chars[r], chars[j]
    strings.append(bytes(chars))
    chars[0] = 98 if chars[0] == 97 else 97
    strings.append(bytes(chars))
check = 0
for _ in range(100000):
    got = are_occurrences_equal(strings[check % 10])
    check = (check * 31 + (2 if got else 1)) % 1000000007
print(f"100000 calls: checksum {check}")
