# LeetCode #3695: Maximize Alternating
# Sum Using Swaps -- the star arm mirrored
# in Python. Given nums and swap pairs that
# may be applied any number of times,
# maximize nums[0] - nums[1] + nums[2] -
# ... . The values in each connected
# component of the swap graph can be
# permuted freely among its positions, so
# the largest values, as many as the
# component has even positions, take the +
# signs and the rest take the - signs.
# Union-find finds the components, the
# (root, value) pairs are sorted to group
# each component's values ascending, and a
# segment scan adds the last even_cnt[root]
# values of each segment and subtracts the
# rest. The output is byte-identical to
# the Kara arms.
#


def max_alt_sum(nums, swaps):
    n = len(nums)
    if n == 0:
        return 0
    parent = list(range(n))
    size = [1] * n

    def find_root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for pair in swaps:
        if len(pair) >= 2:
            u, v = pair[0], pair[1]
            if 0 <= u < n and 0 <= v < n:
                ru = find_root(u)
                rv = find_root(v)
                if ru != rv:
                    if size[ru] < size[rv]:
                        ru, rv = rv, ru
                    parent[rv] = ru
                    size[ru] += size[rv]
    even_cnt = [0] * n
    pairs = []
    for i in range(n):
        r = find_root(i)
        if i % 2 == 0:
            even_cnt[r] += 1
        pairs.append((r, nums[i]))
    pairs.sort()
    ans = 0
    i = 0
    while i < n:
        j = i
        while j < n and pairs[j][0] == pairs[i][0]:
            j += 1
        threshold = j - even_cnt[pairs[i][0]]
        for k in range(i, j):
            if k >= threshold:
                ans += pairs[k][1]
            else:
                ans -= pairs[k][1]
        i = j
    return ans


def fold(check, val):
    return (check * 131
            + ((val % 1000000007) + 1000000007)
            % 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(rng):
    nums = []
    for _ in range(1000):
        hi = rng.next()
        lo = rng.next()
        nums.append(1 + (hi * 32768 + lo)
                    % 1000000000)
    swaps = []
    b = 0
    while b < 1000:
        swaps.append([b, b + 1])
        swaps.append([b + 1, b + 2])
        swaps.append([b + 2, b + 3])
        swaps.append([b + 3, b + 4])
        u = b + rng.next() % 5
        v = b + rng.next() % 5
        swaps.append([u, v])
        b += 5
    return nums, swaps


def random_case(rng):
    n = 1 + rng.next() % 7
    nums = [1 + rng.next() % 9
            for _ in range(n)]
    m = rng.next() % (n + 1)
    swaps = []
    for _ in range(m):
        u = rng.next() % n
        v = rng.next() % n
        swaps.append([u, v])
    return nums, swaps


def main():
    cases = [
        ([1, 2, 3], [[0, 2], [1, 2]]),
        ([1, 2, 3], [[1, 2]]),
        ([1, 1000000000, 1, 1000000000, 1,
          1000000000], []),
        ([], []),
        ([5], []),
        ([5], [[0, 0]]),
        ([1, 100], []),
        ([1, 100], [[0, 1]]),
        ([100, 1], []),
        ([3, 1, 2], []),
        ([3, 1, 2], [[0, 1]]),
        ([1, 3, 2], [[0, 1]]),
        ([1, 2, 3, 4], []),
        ([1, 2, 3, 4], [[0, 3]]),
        ([1, 2, 3, 4], [[0, 1], [1, 2],
                        [2, 3]]),
        ([4, 3, 2, 1], [[0, 1], [1, 2],
                        [2, 3]]),
        ([10, 1, 10, 1], [[0, 2]]),
        ([1, 10, 1, 10], [[0, 2], [1, 3]]),
        ([1, 10, 1, 10], [[0, 1]]),
        ([2, 2, 2], [[0, 1], [1, 2]]),
        ([7, 7], [[0, 1]]),
        ([1000000000, 1], [[0, 1]]),
        ([1, 1000000000], []),
        ([5, 4, 3, 2, 1], []),
        ([1, 2, 3, 4, 5], [[0, 1], [1, 2],
                           [2, 3], [3, 4]]),
        ([1, 2, 3, 4, 5], [[0, 4]]),
        ([9, 1, 8, 2, 7], [[1, 3]]),
        ([9, 1, 8, 2, 7], [[0, 1], [3, 4]]),
        ([1, 100, 2], [[0, 1], [0, 1],
                       [1, 0]]),
        ([-5, 10], [[0, 1]]),
        ([0, 5], [[0, 1]]),
    ]
    print(" ".join(
        str(max_alt_sum(nums, swaps))
        for nums, swaps in cases))
    rng = Lcg(3695)
    big = 0
    for _ in range(20):
        nums, swaps = big_case(rng)
        big = fold(big,
                   max_alt_sum(nums, swaps))
    print(f"big case: checksum {big}")
    rng = Lcg(3695)
    check = 0
    for _ in range(1000):
        nums, swaps = random_case(rng)
        check = fold(check,
                     max_alt_sum(nums, swaps))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
