# LeetCode #3005: Count Elements With Maximum Frequency -- the bench twin
# of frequency.kara: each value's count in a table of 101, then the
# highest count, and every count that reaches it added up.


def max_frequency_elements(nums):
    count = [0] * 101
    for x in nums:
        count[x] += 1
    top = max(count)
    return sum(c for c in count if c == top)


seed = 3005


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, rounds = 100000, 5
    cases = []
    for _ in range(count):
        top = [3, 10, 100][next_random() % 3]
        cases.append([1 + next_random() % top for _ in range(100)])
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            check = (check * 31 + max_frequency_elements(nums) + rnd) % 1000000007
    print(f"{count} arrays of 100 values, {rounds} rounds: checksum {check}")


main()
