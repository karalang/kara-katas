# Mirror of adjacent.kara (the ★ arm): each value ORed with the next.


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def or_array(nums):
    answer = []
    for i in range(len(nums) - 1):
        answer.append(nums[i] | nums[i + 1])
    return answer


def show(v):
    return "[" + ", ".join(map(str, v)) + "]"


def main():
    alternating = [85 if i % 2 == 0 else 42 for i in range(100)]
    answers = [
        or_array([1, 3, 7, 15]),
        or_array([8, 4, 2]),
        or_array([5, 4, 9, 11]),
        or_array([0, 0]),
    ]
    print("[" + ", ".join(show(a) for a in answers) + "]")
    every = or_array(alternating)
    print(f"{len(every)} ORs of 85 and 42, all 127: {'true' if all(v == 127 for v in every) else 'false'}")
    seed = [3173]
    total = 0
    check = 0
    for _ in range(20000):
        n = 2 + next_random(seed) % 99
        nums = [next_random(seed) % 101 for _ in range(n)]
        for v in or_array(nums):
            total += v
            check = (check * 31 + v) % 1000000007
    print(f"20000 random arrays: ORs sum {total}, checksum {check}")


main()
