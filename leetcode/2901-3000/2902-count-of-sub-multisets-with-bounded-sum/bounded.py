# LeetCode #2902: Count of Sub-Multisets With Bounded Sum -- the Python
# mirror of the ★ arm (bounded.kara): the counts by sum, one distinct
# value at a time, as a running sum along each step of the value.

MOD = 1000000007


def count_sub_multisets(nums, l, r):
    total = sum(nums)
    times = {}
    for x in nums:
        times[x] = times.get(x, 0) + 1
    ways = [0] * (total + 1)
    ways[0] = 1
    for v in sorted(times):
        c = times[v]
        if v == 0:
            continue
        nxt = [0] * (total + 1)
        for s in range(total + 1):
            running = ways[s]
            if s >= v:
                running += nxt[s - v]
            if s >= (c + 1) * v:
                running -= ways[s - (c + 1) * v]
            nxt[s] = running % MOD
        ways = nxt
    zeros = times.get(0, 0)
    count = 0
    for s in range(l, min(r, total) + 1):
        count = (count + ways[s]) % MOD
    return count * (zeros + 1) % MOD


seed = 2902


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    a = count_sub_multisets([1, 2, 2, 3], 6, 6)
    b = count_sub_multisets([2, 1, 4, 2, 7], 1, 5)
    c = count_sub_multisets([1, 2, 1, 3, 5, 2], 3, 5)
    zeros = count_sub_multisets([0, 0, 0, 1, 2], 0, 1)
    print(f"{a} {b} {c} {zeros}")
    rising = list(range(1, 200))
    al = count_sub_multisets(rising, 0, 19900)
    half = count_sub_multisets(rising, 9950, 9950)
    top = count_sub_multisets(rising, 19800, 19900)
    ones = count_sub_multisets([1] * 2000, 700, 1300)
    print(f"{al} {half} {top} {ones}")
    total = 0
    check = 0
    for k in range(3050):
        small = k < 3000
        n = next_random() % 8 + 1 if small else next_random() % 200 + 1
        top_value = 7 if small else 41
        nums = [next_random() % top_value for _ in range(n)]
        s = sum(nums)
        l = next_random() % (s + 2)
        r = l + next_random() % (s + 2 - l)
        count = count_sub_multisets(nums, l, r)
        total = (total + count) % MOD
        check = (check * 31 + count) % MOD
        if k == 2999:
            print(f"3000 small cases: counts total {total}, checksum {check}")
            total = 0
            check = 0
    print(f"50 cases of up to 200: counts total {total}, checksum {check}")


main()
