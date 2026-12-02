# LeetCode #2570: Merge Two 2D Arrays by Summing Values -- the ★ arm's
# two-pointer merge, benched; mirrors merge.kara.

MOD = 1000000007


def merge_arrays(nums1, nums2):
    merged = []
    i = j = 0
    while i < len(nums1) or j < len(nums2):
        if j == len(nums2) or (i < len(nums1) and nums1[i][0] < nums2[j][0]):
            merged.append(list(nums1[i]))
            i += 1
        elif i == len(nums1) or nums2[j][0] < nums1[i][0]:
            merged.append(list(nums2[j]))
            j += 1
        else:
            merged.append([nums1[i][0], nums1[i][1] + nums2[j][1]])
            i += 1
            j += 1
    return merged


seed = 2570


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    lists = []
    for _ in range(1000):
        pairs = []
        for id in range(1, 1001):
            if next_random() % 2 == 0:
                pairs.append([id, next_random() % 1000 + 1])
        lists.append(pairs)
    count = len(lists)
    check = 0
    for p in range(10):
        for a in range(count):
            lists[a][next_random() % len(lists[a])][1] += p
        start = check % count
        for i in range(count):
            a = (start + i) % count
            b = (a + 1) % count
            for pair in merge_arrays(lists[a], lists[b]):
                check = (check * 31 + pair[0] * 1001 + pair[1] + p) % MOD
    print(f"10 passes over 1000 lists of ids to 1000: checksum {check}")


main()
