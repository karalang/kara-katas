# LeetCode #2566 bench, Python: the ★ arm (the first digit that is not 9
# raised to 9, the first digit lowered to 0, both read off the decimal
# text) over 300000 numbers, 10 passes.


def remapped(text, frm, to):
    value = 0
    for c in text:
        d = to if c == frm else c
        value = value * 10 + (ord(d) - 48)
    return value


def min_max_difference(num):
    text = str(num)
    first = text[0]
    raise_ = next((c for c in text if c != '9'), None)
    high = remapped(text, raise_, '9') if raise_ is not None else num
    return high - remapped(text, first, '0')


seed = 2566


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    hi = next_random()
    return hi * 32768 + next_random()


nums = [wide_random() % 100000000 + 1 for _ in range(300000)]
n = len(nums)
check = 0
for p in range(10):
    for _ in range(3000):
        at = wide_random() % n
        nums[at] = wide_random() % 100000000 + 1
    start = check % n
    for i in range(n):
        v = min_max_difference(nums[(start + i) % n])
        check = (check * 31 + v + p) % 1000000007
print(f"10 passes over 300000 numbers: checksum {check}")
