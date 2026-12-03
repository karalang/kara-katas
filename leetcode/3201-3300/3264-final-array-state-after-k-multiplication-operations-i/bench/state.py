# LeetCode #3264 -- k times, scan for the smallest value, the first one
# on a tie, and multiply it. The bench, in Python.


def get_final_state(nums, k, multiplier):
    state = list(nums)
    for _ in range(k):
        smallest = 0
        for i in range(1, len(state)):
            if state[i] < state[smallest]:
                smallest = i
        state[smallest] *= multiplier
    return state


seed = 3264


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    # 80000 arrays of 100 values from 1 to 100, the constraints' most,
    # each with k = 10 and a multiplier from 1 to 5, all drawn before any
    # is answered
    cases = []
    for _ in range(80000):
        nums = [1 + next_random() % 100 for _ in range(100)]
        cases.append((nums, 1 + next_random() % 5))
    total = check = 0
    for nums, multiplier in cases:
        for x in get_final_state(nums, 10, multiplier):
            total += x
            check = (check * 31 + x) % 1000000007
    print(f"80000 arrays of 100 values, k = 10: value sum {total}, checksum {check}")


main()
