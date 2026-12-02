# LeetCode #3005: Count Elements With Maximum Frequency -- mirrors
# frequency.kara: each value's count in a table of 101, then the highest
# count, and every count that reaches it added up.


def max_frequency_elements(nums):
    count = [0] * 101
    for x in nums:
        count[x] += 1
    top = max(count)
    return sum(c for c in count if c == top)


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    first = max_frequency_elements([1, 2, 2, 3, 1, 4])
    second = max_frequency_elements([1, 2, 3, 4, 5])
    print(f"{first} {second}")
    same = [7] * 100
    each = list(range(1, 101))
    print(f"{max_frequency_elements(same)} {max_frequency_elements(each)}")
    seed = [3005]
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random(seed) % 100
        top = [1, 3, 10, 100][next_random(seed) % 4]
        nums = [1 + next_random(seed) % top for _ in range(n)]
        got = max_frequency_elements(nums)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"20000 random arrays: {total} counted, checksum {check}")


main()
