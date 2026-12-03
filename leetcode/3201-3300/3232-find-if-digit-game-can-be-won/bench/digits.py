# LeetCode #3232 -- Alice takes the side with the larger sum: the
# single-digit numbers or the double-digit ones. She loses only when
# the two sums are equal. O(n)


def can_alice_win(nums):
    single = sum(x for x in nums if x < 10)
    double = sum(x for x in nums if x >= 10)
    return single != double



def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    seed = [3232]
    arrays = []
    for _ in range(20000):
        nums = []
        if next_random(seed) % 2 == 0:
            for _ in range(100):
                if next_random(seed) % 2 == 0:
                    nums.append(1 + next_random(seed) % 9)
                else:
                    nums.append(10 + next_random(seed) % 90)
        else:
            doubles = 1 + next_random(seed) % 4
            owed = 0
            for _ in range(doubles):
                d = 10 + next_random(seed) % 90
                nums.append(d)
                owed += d
            while owed > 0:
                s = min(5 + next_random(seed) % 5, owed)
                nums.append(s)
                owed -= s
        arrays.append(nums)
    wins = 0
    check = 0
    for _ in range(50):
        for nums in arrays:
            won = can_alice_win(nums)
            if won:
                wins += 1
            check = (check * 31 + (len(nums) if won else 1000)) % 1000000007
    print(f"20000 arrays, 50 rounds: Alice wins {wins}, checksum {check}")


main()
