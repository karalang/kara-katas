# LeetCode #2902: Count of Sub-Multisets With Bounded Sum -- the bench's
# Python mirror (see bounded.kara).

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


def main():
    seed = 2902

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    count, rounds, n = 10, 4, 200
    cases = []
    for _ in range(count):
        nums = [next_random() % 200 for _ in range(n)]
        s = sum(nums)
        l = next_random() % (s // 2)
        r = l + next_random() % (s - l + 1)
        cases.append((nums, l, r))
    total = 0
    check = 0
    for rnd in range(rounds):
        for nums, l, r in cases:
            got = count_sub_multisets(nums, l, r)
            total = (total + got) % MOD
            check = (check * 31 + got + rnd) % MOD
    print(f"{count} cases of {n}, {rounds} rounds: counts total {total}, checksum {check}")


main()
