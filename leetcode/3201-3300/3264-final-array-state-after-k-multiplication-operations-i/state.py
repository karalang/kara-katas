# LeetCode #3264 -- Python mirror of the starred arm: k times, scan for
# the smallest value, the first one on a tie, and multiply it.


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


def fold(v):
    h = 0
    for x in v:
        h = (h * 31 + x) % 1000000007
    return h


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    print(show(get_final_state([2, 1, 3, 5, 6], 5, 2)))
    print(show(get_final_state([1, 2], 3, 4)))
    print(show(get_final_state([3, 1, 2], 10, 1)))
    print(show(get_final_state([5, 5, 5, 5], 6, 3)))
    print(show(get_final_state([1, 100], 10, 2)))
    flat = [100] * 100
    random = [1 + next_random() % 100 for _ in range(100)]
    print(f"{fold(get_final_state(flat, 10, 5))} {fold(get_final_state(random, 10, 2))} {fold(get_final_state(random, 10, 5))}")
    total = check = 0
    for _ in range(3000):
        n = 1 + next_random() % 100
        nums = [1 + next_random() % 100 for _ in range(n)]
        k = 1 + next_random() % 10
        multiplier = 1 + next_random() % 5
        state = get_final_state(nums, k, multiplier)
        total += sum(state)
        check = (check * 31 + fold(state)) % 1000000007
    print(f"3000 random arrays: value sum {total}, checksum {check}")


main()
