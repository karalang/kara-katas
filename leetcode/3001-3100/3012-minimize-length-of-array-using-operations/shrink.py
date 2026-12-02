# LeetCode #3012: Minimize Length of Array Using Operations -- mirrors
# shrink.kara: 1 when some value is not a multiple of the smallest, else
# the smallest's copies paired off.


def minimum_array_length(nums):
    m = min(nums)
    if any(x % m != 0 for x in nums):
        return 1
    copies = sum(1 for x in nums if x == m)
    return (copies + 1) // 2


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    first = minimum_array_length([1, 4, 3, 1])
    second = minimum_array_length([5, 5, 5, 10, 5])
    third = minimum_array_length([2, 3, 4])
    print(f"{first} {second} {third}")
    n = 100000
    sevens = [7] * n
    threes = [3 if i < 5 else 3 * (2 + i % 1000) for i in range(n)]
    even = minimum_array_length(threes)
    threes[n - 1] = 1000000001
    print(f"{minimum_array_length(sevens)} {even} {minimum_array_length(threes)}")
    seed = [3012]
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random(seed) % 200
        base = 1 + next_random(seed) % 6
        wild = next_random(seed) % 4 == 0
        if wild:
            nums = [1 + (next_random(seed) * 65536 + next_random(seed)) % 1000000000 for _ in range(n)]
        else:
            nums = [base * (1 + next_random(seed) % 4) for _ in range(n)]
        length = minimum_array_length(nums)
        total += length
        check = (check * 31 + length) % 1000000007
    print(f"20000 random arrays: length {total}, checksum {check}")


main()
