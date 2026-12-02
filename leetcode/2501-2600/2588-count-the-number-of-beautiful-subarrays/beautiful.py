# LeetCode #2588: Count the Number of Beautiful Subarrays -- Python mirror
# of the ★ arm (beautiful.kara): a subarray is beautiful when its XOR is
# 0, so count, for each prefix XOR, the earlier prefixes equal to it.


def beautiful_subarrays(nums):
    seen = {0: 1}
    prefix = 0
    count = 0
    for x in nums:
        prefix ^= x
        earlier = seen.get(prefix, 0)
        count += earlier
        seen[prefix] = earlier + 1
    return count


# ---- test harness ---------------------------------------------------------

seed = 2588


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(nums):
    return "[" + ", ".join(str(x) for x in nums) + "]"


def main():
    fixed = [
        [4, 3, 1, 2, 4],
        [1, 10, 4],
        [0],
        [0, 0, 0],
        [7, 7, 7, 7],
        [5],
    ]
    for nums in fixed:
        print(f"{show(nums)} -> {beautiful_subarrays(nums)}")
    print(f"3000 of 10^6 -> {beautiful_subarrays([1000000] * 3000)}")
    for count, most, top in [(2000, 12, 8), (20, 300, 16)]:
        total = 0
        check = 0
        for _ in range(count):
            n = next_random() % most + 1
            nums = [next_random() % top for _ in range(n)]
            answer = beautiful_subarrays(nums)
            total += answer
            check = (check * 31 + answer) % 1000000007
        print(f"{count} arrays of up to {most} values below {top}: total {total}, checksum {check}")


main()
