# LeetCode #2566: Maximum Difference by Remapping a Digit -- Python mirror
# of the ★ arm: the first digit that is not 9 raised to 9 everywhere, the
# first digit lowered to 0 everywhere, both read off the decimal text.


def remapped(text, frm, to):
    value = 0
    for c in text:
        d = to if c == frm else c
        value = value * 10 + int(d)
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


for num in [11891, 90, 1, 99999, 100000000, 98989898, 10, 5055]:
    print(f"{num} -> {min_max_difference(num)}")
for group in range(2):
    total = 0
    check = 0
    for _ in range(2000):
        if group == 0:
            length = next_random() % 8 + 1
            v = [1, 9][next_random() % 2]
            for _ in range(1, length):
                v = v * 10 + [0, 1, 9][next_random() % 3]
            num = v
        else:
            num = wide_random() % 100000000 + 1
        answer = min_max_difference(num)
        total += answer
        check = (check * 31 + answer) % 1000000007
    print(f"group {group}: total {total}, checksum {check}")
