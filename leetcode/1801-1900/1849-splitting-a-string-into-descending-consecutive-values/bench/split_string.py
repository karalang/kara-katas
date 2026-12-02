# LeetCode #1849: Splitting a String Into Descending Consecutive Values --
# the bench in Python: the ★ arm over 5 * 10^5 calls on one list of 10^4
# strings of up to 20 digits, built once, half a run of values from up to
# 32767 down, as many as fit, half 20 digits from 0 to 2, each call's
# string drawn from the checksum so far. Each call is handed the string
# itself, not a copy.


def rest_descends(digits, at, prev):
    if at == len(digits):
        return True
    value = 0
    for end in range(at, len(digits)):
        value = value * 10 + digits[end]
        if value == prev - 1 and rest_descends(digits, end + 1, value):
            return True
        if value >= prev:
            return False
    return False


def split_string(s):
    digits = [int(c) for c in s]
    first = 0
    for end in range(len(digits) - 1):
        first = first * 10 + digits[end]
        if first >= 10_000_000_000:
            return False
        if rest_descends(digits, end + 1, first):
            return True
    return False


seed = 1849


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


strings = []
for i in range(10000):
    s = ""
    if i % 2 == 0:
        value = next_random()
        while value >= 0 and len(s) + len(str(value)) <= 20:
            s += str(value)
            value -= 1
    else:
        for _ in range(20):
            s += str(next_random() % 3)
    strings.append(s)
check = 0
for call in range(500000):
    split = split_string(strings[(check * 7 + call) % 10000])
    check = (check * 31 + (2 if split else 1)) % 1000000007
print(f"500000 calls: checksum {check}")
