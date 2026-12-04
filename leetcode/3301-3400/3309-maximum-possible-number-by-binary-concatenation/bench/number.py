# LeetCode #3309 -- the bench, in Python, the same as number.kara: each of the six orders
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



def main():
    # every triple of values from 1 to 115, in order
    total = 0
    check = 0
    for a in range(1, 115 + 1):
        for b in range(1, 115 + 1):
            for c in range(1, 115 + 1):
                best = max_good_number([a, b, c])
                total += best
                check = (check * 31 + best) % 1000000007
    print(f"every triple up to 115: sum {total}, checksum {check}")


main()
