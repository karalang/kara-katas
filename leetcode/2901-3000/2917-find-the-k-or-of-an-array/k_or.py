# LeetCode #2917: Find the K-or of an Array -- the Python mirror of the ★
# arm (k_or.kara): bit by bit, the numbers with the bit set counted.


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

    print(f"{find_k_or([7, 12, 9, 8, 9, 15], 4)} {find_k_or([2, 12, 1, 11, 4, 5], 6)} {find_k_or([10, 8, 5, 9, 11, 6, 8], 1)}")
    print(find_k_or([2147483647] * 50, 50))
    zero = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 50
        odds = 2 + next_random() % 7
        nums = []
        for _ in range(n):
            x = 0
            for bit in range(31):
                if next_random() % odds == 0:
                    x |= 1 << bit
            nums.append(x)
        k = 1 + next_random() % n
        answer = find_k_or(nums, k)
        if answer == 0:
            zero += 1
        check = (check * 31 + answer) % 1000000007
    print(f"20000 random cases: {zero} zero, checksum {check}")


main()
