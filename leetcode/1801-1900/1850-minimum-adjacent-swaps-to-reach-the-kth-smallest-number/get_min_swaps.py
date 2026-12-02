# LeetCode #1850: Minimum Adjacent Swaps to Reach the Kth Smallest Number
# -- the ★ arm in Python


def next_permutation(digits):
    n = len(digits)
    i = n - 2
    while digits[i] >= digits[i + 1]:
        i -= 1
    j = n - 1
    while digits[j] <= digits[i]:
        j -= 1
    digits[i], digits[j] = digits[j], digits[i]
    digits[i + 1:] = digits[i + 1:][::-1]


def get_min_swaps(num, k):
    start = list(num)
    target = start[:]
    for _ in range(k):
        next_permutation(target)
    current = start
    swaps = 0
    for i in range(len(current)):
        j = i
        while current[j] != target[i]:
            j += 1
        while j > i:
            current[j], current[j - 1] = current[j - 1], current[j]
            j -= 1
            swaps += 1
    return swaps


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def advance(d):
    i = len(d) - 2
    while d[i] >= d[i + 1]:
        i -= 1
    j = len(d) - 1
    while d[j] <= d[i]:
        j -= 1
    d[i], d[j] = d[j], d[i]
    d[i + 1:] = d[i + 1:][::-1]


def arrangements(d):
    counts = [0] * 10
    total = 1
    for i, x in enumerate(d):
        counts[x] += 1
        total = total * (i + 1) // counts[x]
    return total


def text(d):
    return "".join(str(x) for x in d)


def main():
    global seed
    print(f"{get_min_swaps('5489355142', 4)} {get_min_swaps('11112', 4)} {get_min_swaps('00123', 1)}")
    print(f"{get_min_swaps('12', 1)} {get_min_swaps('1001', 2)} {get_min_swaps('98765432101', 1)} {get_min_swaps('1234', 23)} {get_min_swaps('0000000001', 1)}")
    seed = 1850
    wide = [next_random() % 10 for _ in range(1000)]
    fall = "0" + "".join(str(d) * 100 for d in range(9, 0, -1))
    print(f"the most: {get_min_swaps(text(wide), 1000)} {get_min_swaps(fall, 1)} {get_min_swaps(fall, 1000)}")
    check = 0
    cases = 0
    while cases < 3000:
        n = 2 + next_random() % 11
        d = []
        for _ in range(n):
            d.append(next_random() % 10 if next_random() % 4 == 0 else next_random() % 4)
        d.sort()
        total = arrangements(d)
        if total < 2:
            continue
        skip = next_random() % min(total - 1, 50)
        for _ in range(skip):
            advance(d)
        k = 1 + next_random() % min(total - 1 - skip, 20)
        check = (check * 31 + get_min_swaps(text(d), k)) % 1000000007
        cases += 1
    print(f"3000 random cases: checksum {check}")


main()
