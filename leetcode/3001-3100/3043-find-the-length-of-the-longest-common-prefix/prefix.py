# LeetCode #3043 -- the ★ arm's mirror: every prefix of arr1 in a set,
# each number of arr2 cut down a digit at a time until it is found.


def digit_count(x):
    count = 0
    while x > 0:
        x //= 10
        count += 1
    return count


def longest_common_prefix(arr1, arr2):
    prefixes = set()
    for x in arr1:
        p = x
        while p > 0:
            prefixes.add(p)
            p //= 10
    best = 0
    for y in arr2:
        p = y
        while p > 0 and p not in prefixes:
            p //= 10
        best = max(best, digit_count(p))
    return best


seed = 3043


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_number(digits, longest):
    length = 1 + nr() % longest
    x = 0
    for _ in range(length):
        x = x * 10 + 1 + nr() % digits
    return x


def main():
    print(f"{longest_common_prefix([1, 10, 100], [1000])} {longest_common_prefix([1, 2, 3], [4, 4, 4])}")
    low = [10000000 + i * 7 for i in range(50000)]
    high = [50000000 + i * 3 for i in range(50000)]
    near = [10000000 + i * 5 + 1 for i in range(50000)]
    print(f"{longest_common_prefix(low, high)} {longest_common_prefix(low, near)}")
    total = 0
    check = 0
    for _ in range(20000):
        digits = [1, 2, 3][nr() % 3]
        longest = [2, 5, 8][nr() % 3]
        n = 1 + nr() % 50
        m = 1 + nr() % 50
        arr1 = [random_number(digits, longest) for _ in range(n)]
        arr2 = [random_number(digits, longest) for _ in range(m)]
        length = longest_common_prefix(arr1, arr2)
        total += length
        check = (check * 31 + length) % 1000000007
    print(f"20000 random pairs: length sum {total}, checksum {check}")


main()
