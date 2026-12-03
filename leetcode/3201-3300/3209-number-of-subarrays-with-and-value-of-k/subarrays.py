# LeetCode #3209 -- the distinct-ANDs arm in Python, mirrored line for line.


def count_subarrays(nums, k):
    ending = []
    count = 0
    for x in nums:
        nxt = []
        for value, starts in ending:
            v = value & x
            if len(nxt) > 0 and nxt[-1][0] == v:
                nxt[-1][1] += starts
            else:
                nxt.append([v, starts])
        if len(nxt) > 0 and nxt[-1][0] == x:
            nxt[-1][1] += 1
        else:
            nxt.append([x, 1])
        for value, starts in nxt:
            if value == k:
                count += starts
        ending = nxt
    return count


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def draw(width, odds, seed):
    return sum(1 << b for b in range(width) if next_random(seed) % odds != 0)


def fold_and(values):
    a = 536870911
    for v in values:
        a &= v
    return a


def main():
    cases = [([1, 1, 1], 1), ([1, 1, 2], 1), ([1, 2, 3], 2), ([4, 2, 1], 0), ([5, 7, 13], 9)]
    answers = [count_subarrays(nums, k) for nums, k in cases]
    print("[" + ", ".join(str(a) for a in answers) + "]")
    seed = [3209]
    same = [1000000000] * 100000
    dense = [draw(29, 30, seed) for _ in range(100000)]
    dense_k = fold_and(dense[500:520])
    narrow = [draw(3, 2, seed) for _ in range(100000)]
    print(f"[{count_subarrays(same, 1000000000)}, {count_subarrays(dense, dense_k)}, {count_subarrays(narrow, 0)}]")
    total = 0
    check = 0
    for t in range(3000):
        n = 1 + next_random(seed) % 40
        width = 3 if t % 2 == 0 else 29
        odds = 2 + next_random(seed) % 8
        nums = [draw(width, odds, seed) for _ in range(n)]
        l = next_random(seed) % n
        r = l + next_random(seed) % (n - l)
        k = fold_and(nums[l:r + 1])
        count = count_subarrays(nums, k)
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"3000 random arrays: count sum {total}, checksum {check}")


main()
