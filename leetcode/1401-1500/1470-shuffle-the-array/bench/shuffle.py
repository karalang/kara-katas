def shuffle(nums, n):
    out = []
    for i in range(n):
        out.append(nums[i])
        out.append(nums[i + n])
    return out


seed = 1470


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    arrays = [[1 + next_random() % 1000 for _ in range(1000)] for _ in range(1000)]
    check = 0
    for pass_ in range(200):
        for p in range(1000):
            k = check % 1000
            arrays[p][k] = 1 + (check // 7) % 1000
            got = shuffle(arrays[p], 500)
            s = 0
            for j, x in enumerate(got):
                s += x * (j + 1)
            check = (check * 31 + s + pass_) % 1000000007
    print(f"200 passes over 1000 arrays of 1000 values: checksum {check}")


main()
