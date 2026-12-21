# LeetCode #1474 bench -- Python: the star arm, same workload.
def delete_nodes(head, m, n):
    out = []
    i = 0
    while i < len(head):
        for _ in range(m):
            if i < len(head):
                out.append(head[i])
                i += 1
        i += n
    return out

seed = 1474
check = 0
for _ in range(200):
    head = []
    for _ in range(100000):
        seed = (seed * 1103515245 + 12345) % 2147483648
        head.append((seed // 65536) % 1000)
    got = delete_nodes(head, 3, 7)
    check = (check * 131 + len(got) * 100000 + sum(got) % 100000) % 1000000007
print(f"200 rounds of 100000 nodes: checksum {check}")
