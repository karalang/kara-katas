# LeetCode #2974: Minimum Number Game -- the bench mirror of game.kara:
# the numbers sorted with each pair swapped.


def number_game(nums):
    arr = sorted(nums)
    for i in range(0, len(arr), 2):
        arr[i], arr[i + 1] = arr[i + 1], arr[i]
    return arr


SEED = [2974]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def main():
    count, rounds = 100000, 10
    cases = [[1 + next_random() % 100 for _ in range(100)] for _ in range(count)]
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            arr = number_game(nums)
            check = (check * 31 + arr[0] * 101 + arr[99] + rnd) % 1000000007
    print(f"{count} lists of 100 numbers, {rounds} rounds: checksum {check}")


main()
