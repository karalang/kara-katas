# LeetCode #3309 -- Python mirror of number.kara: each of the six orders
# of the three numbers joined by shifting left by the next one's bit
# length and or-ing it in, and the largest kept.


def bit_length(x):
    return x.bit_length()


def join(a, b):
    return (a << bit_length(b)) | b


def max_good_number(nums):
    best = 0
    for i in range(3):
        for j in range(3):
            for k in range(3):
                if i != j and j != k and i != k:
                    best = max(best, join(join(nums[i], nums[j]), nums[k]))
    return best


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    examples = [[1, 2, 3], [2, 8, 16], [127, 127, 127], [1, 1, 1], [64, 1, 4]]
    print("[" + ", ".join(str(max_good_number(nums)) for nums in examples) + "]")
    total = 0
    check = 0
    for a in range(1, 25):
        for b in range(1, 25):
            for c in range(1, 25):
                best = max_good_number([a, b, c])
                total += best
                check = (check * 31 + best) % 1000000007
    print(f"every triple up to 24: sum {total}, checksum {check}")
    seed = 3309
    total = 0
    check = 0
    for _ in range(2000):
        nums = [1 + next_random() % 127 for _ in range(3)]
        best = max_good_number(nums)
        total += best
        check = (check * 31 + best) % 1000000007
    print(f"2000 random triples: sum {total}, checksum {check}")


main()
