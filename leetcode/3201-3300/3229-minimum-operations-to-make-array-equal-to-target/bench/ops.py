# LeetCode #3229 -- work on the differences d = target - nums. One
# operation moves a stretch of d by 1 toward 0, so where d keeps its
# sign a place can ride the operations of its left neighbour and pays
# only what it rises above it; where the sign turns, or at the start,
# it pays its whole size. One pass. O(n)


def minimum_operations(nums, target):
    total = 0
    previous = 0
    for i in range(len(nums)):
        d = target[i] - nums[i]
        if (d > 0 and previous > 0) or (d < 0 and previous < 0):
            total += max(abs(d) - abs(previous), 0)
        else:
            total += abs(d)
        previous = d
    return total



def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    seed = [3229]
    pairs = []
    for _ in range(10):
        nums = [50000000 + next_random(seed) % 1000 for _ in range(100000)]
        target = []
        lean = 0
        for i in range(100000):
            if next_random(seed) % 50 == 0:
                lean = next_random(seed) % 2000 - 1000
            target.append(nums[i] + lean + next_random(seed) % 200 - 100)
        pairs.append((nums, target))
    total = 0
    check = 0
    for _ in range(25):
        for nums, target in pairs:
            ops = minimum_operations(nums, target)
            total += ops
            check = (check * 31 + ops) % 1000000007
    print(f"10 pairs of 100000 values, 25 rounds: operation sum {total}, checksum {check}")


main()
