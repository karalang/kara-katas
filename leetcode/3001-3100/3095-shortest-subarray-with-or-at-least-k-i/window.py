# LeetCode #3095 -- the ★ arm's mirror: a sliding window counting, for
# each of 30 bits, how many of its values hold it, shrunk from the left
# while its OR still reaches k.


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
    print(f"{minimum_subarray_length([1, 2, 3], 2)} {minimum_subarray_length([2, 1, 8], 10)} {minimum_subarray_length([1, 2], 0)}")
    seed = 3095

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    sparse = [sum(1 << b for b in range(6) if nr() % 8 == 0) for _ in range(100000)]
    print(f"{minimum_subarray_length(sparse, 63)} {minimum_subarray_length(sparse, 40)}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + nr() % 50
        nums = [nr() % 51 for _ in range(n)]
        k = nr() % 64
        length = minimum_subarray_length(nums, k)
        total += length
        check = (check * 31 + length + 1) % 1000000007
    print(f"20000 random arrays: length sum {total}, checksum {check}")


main()
