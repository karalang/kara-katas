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


def show(b):
    return "true" if b else "false"


def main():
    cases = [[1, 2, 3, 4, 10], [1, 2, 3, 4, 5, 14], [5, 5, 5, 25], [10], [9, 9], [1, 9, 10]]
    print("[" + ", ".join(show(can_alice_win(nums)) for nums in cases) + "]")
    wins = 0
    check = 0
    for a in range(1, 10):
        for b in range(1, 10):
            for c in range(10, 100):
                won = can_alice_win([a, b, c])
                if won:
                    wins += 1
                check = (check * 3 + (1 if won else 2)) % 1000000007
    print(f"two singles and a double: Alice wins {wins} of 7290, checksum {check}")
    seed = [3232]
    wins = 0
    mixed = 0
    for _ in range(3000):
        nums = []
        if next_random(seed) % 2 == 0:
            n = 1 + next_random(seed) % 100
            for _ in range(n):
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
                nums.insert(next_random(seed) % (len(nums) + 1), s)
                owed -= s
        won = can_alice_win(nums)
        if won:
            wins += 1
        mixed = (mixed * 31 + (len(nums) if won else 1000)) % 1000000007
    print(f"3000 random arrays: Alice wins {wins}, checksum {mixed}")


main()
