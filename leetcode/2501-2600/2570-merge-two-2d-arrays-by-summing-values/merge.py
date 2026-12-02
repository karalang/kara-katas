# LeetCode #2570: Merge Two 2D Arrays by Summing Values -- mirrors the ★
# arm, merge.kara: two pointers over the two lists sorted by id.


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


def draw(top):
    pairs = []
    for id in range(1, top + 1):
        if next_random() % 3 == 0:
            pairs.append([id, next_random() % 1000 + 1])
    if not pairs:
        a = next_random() % top + 1
        pairs.append([a, next_random() % 1000 + 1])
    return pairs


def show(v):
    return "[" + ", ".join("[" + ", ".join(str(x) for x in p) + "]" for p in v) + "]"


def main():
    fixed = [
        ([[1, 2], [2, 3], [4, 5]], [[1, 4], [3, 2], [4, 1]]),
        ([[2, 4], [3, 6], [5, 5]], [[1, 3], [4, 3]]),
        ([[1, 1]], [[1, 1]]),
        ([[1000, 1000]], [[1, 1000]]),
        ([[1, 5], [2, 5], [3, 5]], [[4, 7], [5, 7]]),
        ([[7, 1], [8, 2]], [[2, 9], [7, 3], [9, 4]]),
        ([[3, 3], [6, 6], [9, 9]], [[3, 1], [6, 1], [9, 1]]),
    ]
    for nums1, nums2 in fixed:
        print(f"{show(nums1)} + {show(nums2)} -> {show(merge_arrays(nums1, nums2))}")
    for count, top in [(2000, 12), (20, 1000)]:
        pairs = total = check = 0
        for _ in range(count):
            nums1 = draw(top)
            nums2 = draw(top)
            for p in merge_arrays(nums1, nums2):
                pairs += 1
                total += p[1]
                check = (check * 31 + p[0] * 1001 + p[1]) % 1000000007
        print(f"{count} cases with ids to {top}: {pairs} pairs, total {total}, checksum {check}")


if __name__ == "__main__":
    main()
