# LeetCode #2657: Find the Prefix Common Array of Two Arrays -- Python
# mirror of the ★ arm. Each number is counted as it appears in either
# array; the second time a number is seen, it is in both prefixes, and the
# common count grows by one.


def find_the_prefix_common_array(a, b):
    seen = [0] * (len(a) + 1)
    common = 0
    out = []
    for i in range(len(a)):
        for x in (a[i], b[i]):
            seen[x] += 1
            if seen[x] == 2:
                common += 1
        out.append(common)
    return out


seed = 2657


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def permutation(n):
    p = list(range(1, n + 1))
    for i in range(n - 1, 0, -1):
        j = next_random() % (i + 1)
        p[i], p[j] = p[j], p[i]
    return p


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    fixed = [([1, 3, 2, 4], [3, 1, 2, 4]), ([2, 3, 1], [3, 1, 2]), ([1], [1]),
             ([1, 2], [2, 1]), ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
             ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1])]
    for a, b in fixed:
        print(f"{show(a)} {show(b)} -> {show(find_the_prefix_common_array(a, b))}")
    for count, most in [(2000, 10), (3, 50)]:
        total = 0
        check = 0
        for _ in range(count):
            n = most if count == 3 else next_random() % most + 1
            a = permutation(n)
            b = permutation(n)
            for c in find_the_prefix_common_array(a, b):
                total += c
                check = (check * 31 + c) % 1000000007
        print(f"{count} pairs of up to {most} numbers: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
