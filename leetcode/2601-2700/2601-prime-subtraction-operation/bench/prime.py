# LeetCode #2601: Prime Subtraction Operation -- the ★ arm in Python,
# benched: the same sieve and greedy and the same workload as prime.kara.

def prime_sub_operation(nums):
    prime = [True] * 1001
    prime[0] = prime[1] = False
    for i in range(2, 1001):
        if prime[i]:
            for j in range(i * i, 1001, i):
                prime[j] = False
    largest_below = [0] * 1002
    for m in range(1, 1002):
        largest_below[m] = m - 1 if prime[m - 1] else largest_below[m - 1]
    prev = 0
    for x in nums:
        if x <= prev:
            return False
        prev = x - largest_below[x - prev]
    return True


seed = 2601


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    nums = []
    x = 0
    for _ in range(150):
        x = min(max(x + next_random() % 14 - 3, 1), 1000)
        nums.append(x)
    check = 0
    for pass_ in range(200000):
        i = next_random() % 150
        nums[i] = min(max(nums[i] + next_random() % 7 - 3, 1), 1000)
        answer = 1 if prime_sub_operation(nums) else 0
        check = (check * 31 + answer + pass_) % 1000000007
    print(f"200000 passes over 150 numbers: checksum {check}")


main()
