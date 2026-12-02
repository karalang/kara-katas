# LeetCode #3095 bench -- the ★ arm's mirror: a sliding window counting,
# for each of 30 bits, how many of its values hold it.


def or_of(bits):
    return sum(1 << b for b in range(30) if bits[b] > 0)


def minimum_subarray_length(nums, k):
    bits = [0] * 30
    best = -1
    left = 0
    for right in range(len(nums)):
        for b in range(30):
            bits[b] += (nums[right] >> b) & 1
        while left <= right and or_of(bits) >= k:
            length = right - left + 1
            if best < 0 or length < best:
                best = length
            for b in range(30):
                bits[b] -= (nums[left] >> b) & 1
            left += 1
    return best


def main():
    count, size = 2, 200000
    seed = 3095

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for _ in range(count):
        # each of 20 bits held with chance 1/16
        cases.append([sum(1 << b for b in range(20) if nr() % 16 == 0) for _ in range(size)])
    check = 0
    for i, nums in enumerate(cases):
        k = (1 << 20) - 1 - 4096 * i
        check = (check * 31 + minimum_subarray_length(nums, k) + 1) % 1000000007
    print(f"{count} arrays of {size} values: checksum {check}")


main()
