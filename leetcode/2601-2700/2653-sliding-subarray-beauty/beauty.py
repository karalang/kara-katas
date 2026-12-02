# LeetCode #2653: Sliding Subarray Beauty -- Python mirror of the ★ arm.
# A count of each value from -50 to -1 is kept for the window as it
# slides, and the beauty is found by walking the counts up from -50 until
# x negatives have been passed, or 0 when there are fewer.


def get_subarray_beauty(nums, k, x):
    count = [0] * 50
    out = []
    for i, v in enumerate(nums):
        if v < 0:
            count[v + 50] += 1
        if i >= k and nums[i - k] < 0:
            count[nums[i - k] + 50] -= 1
        if i >= k - 1:
            seen = 0
            beauty = 0
            for j in range(50):
                seen += count[j]
                if seen >= x:
                    beauty = j - 50
                    break
            out.append(beauty)
    return out


class Rng:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def show(v):
    return "[" + ", ".join(str(a) for a in v) + "]"


def main():
    fixed = [
        ([1, -1, -3, -2, 3], 3, 2),
        ([-1, -2, -3, -4, -5], 2, 2),
        ([-3, 1, 2, -3, 0, -3], 2, 1),
        ([5, -5], 1, 1),
        ([4, 0, 7, 1], 2, 1),
        ([-2, -7, -1, -9], 3, 3),
        ([-50, 50, -50, 50], 3, 2),
    ]
    for nums, k, x in fixed:
        print(f"{show(nums)} k {k} x {x} -> {show(get_subarray_beauty(nums, k, x))}")
    rng = Rng(2653)
    for count, most in [(2000, 10), (3, 1000)]:
        total = check = 0
        for _ in range(count):
            n = most if count == 3 else rng.next() % most + 1
            nums = [rng.next() % 101 - 50 for _ in range(n)]
            k = rng.next() % min(n, 100) + 1
            x = rng.next() % k + 1
            for b in get_subarray_beauty(nums, k, x):
                total += b
                check = (check * 31 + b + 50) % 1000000007
        print(f"{count} arrays of up to {most} numbers: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
