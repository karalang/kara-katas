# LeetCode #2657: Find the Prefix Common Array of Two Arrays -- the ★ arm
# in Python, benched: each number counted as it appears in either array,
# the common count grown the second time a number is seen, and the same
# workload as common.kara.

seed = 2657


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def place(n):
    a = next_random()
    b = next_random()
    return (a * 32768 + b) % n


def find_the_prefix_common_array(a, b):
    n = len(a)
    seen = [0] * (n + 1)
    common = 0
    out = []
    for i in range(n):
        for x in (a[i], b[i]):
            seen[x] += 1
            if seen[x] == 2:
                common += 1
        out.append(common)
    return out


def main():
    n = 500000
    a = list(range(1, n + 1))
    b = list(range(1, n + 1))
    for i in range(n - 1, 0, -1):
        j = place(i + 1)
        a[i], a[j] = a[j], a[i]
        k = place(i + 1)
        b[i], b[k] = b[k], b[i]
    check = 0
    for p in range(40):
        for _ in range(1000):
            i = place(n)
            j = place(n)
            a[i], a[j] = a[j], a[i]
            k = place(n)
            l = place(n)
            b[k], b[l] = b[l], b[k]
        total = sum(find_the_prefix_common_array(a, b))
        check = (check * 1009 + total + p) % 1000000007
    print(f"40 passes over two permutations of 500000: checksum {check}")


main()
