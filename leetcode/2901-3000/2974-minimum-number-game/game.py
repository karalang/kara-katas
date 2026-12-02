# LeetCode #2974: Minimum Number Game -- the mirror of game.kara: the
# numbers sorted with each pair swapped.


def number_game(nums):
    arr = sorted(nums)
    for i in range(0, len(arr), 2):
        arr[i], arr[i + 1] = arr[i + 1], arr[i]
    return arr


SEED = [0]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def fold(arr):
    check = 0
    for x in arr:
        check = (check * 31 + x) % 1000000007
    return check


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    print(f"{show(number_game([5, 4, 2, 3]))} {show(number_game([2, 5]))}")
    falling = [100 - i for i in range(100)]
    equal = [7] * 100
    print(f"{fold(number_game(falling))} {fold(number_game(equal))}")
    SEED[0] = 2974
    total = 0
    check = 0
    for _ in range(20000):
        n = 2 * (1 + next_random() % 50)
        top = [3, 10, 100][next_random() % 3]
        nums = [1 + next_random() % top for _ in range(n)]
        arr = number_game(nums)
        total += arr[0]
        check = (check * 31 + fold(arr)) % 1000000007
    print(f"20000 random lists: first numbers {total}, checksum {check}")


main()
