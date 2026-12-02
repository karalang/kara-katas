# Mirror of adjacent.kara's bench (the ★ arm).


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def or_array(nums):
    answer = []
    for i in range(len(nums) - 1):
        answer.append(nums[i] | nums[i + 1])
    return answer


def main():
    seed = [3173]
    arrays = [[next_random(seed) % 101 for _ in range(100)] for _ in range(40000)]
    total = 0
    check = 0
    for _ in range(6):
        for nums in arrays:
            for v in or_array(nums):
                total += v
                check = (check * 31 + v) % 1000000007
    print(f"40000 arrays of 100 values, 6 rounds: ORs sum {total}, checksum {check}")


main()
