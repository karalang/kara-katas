# LeetCode #2917: Find the K-or of an Array -- the bench's Python mirror
# (see k_or.kara).


def find_k_or(nums, k):
    answer = 0
    for bit in range(31):
        if sum(1 for x in nums if (x >> bit) & 1 == 1) >= k:
            answer |= 1 << bit
    return answer


def main():
    seed = 2917

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    count, rounds, n = 4000, 30, 50
    cases = []
    for _ in range(count):
        odds = 2 + next_random() % 7
        nums = []
        for _ in range(n):
            x = 0
            for bit in range(31):
                if next_random() % odds == 0:
                    x |= 1 << bit
            nums.append(x)
        cases.append(nums)
    check = 0
    for rnd in range(rounds):
        for c, nums in enumerate(cases):
            k = 1 + (c + rnd * 7) % n
            check = (check * 31 + find_k_or(nums, k)) % 1000000007
    print(f"{count} arrays of {n}, {rounds} rounds: checksum {check}")


main()
