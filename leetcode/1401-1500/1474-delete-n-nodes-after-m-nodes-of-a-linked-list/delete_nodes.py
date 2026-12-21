# LeetCode #1474 mirror of the star arm.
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

def main():
    show = lambda xs: ",".join(str(x) for x in xs)
    print(f"{show(delete_nodes(list(range(1,14)),2,3))} | {show(delete_nodes(list(range(1,12)),1,3))} | "
          f"{show(delete_nodes(list(range(1,12)),3,1))} | {show(delete_nodes([1,2],5,1))}")
    kept = delete_nodes(list(range(100000)), 3, 7)
    print(f"100000 nodes: {len(kept)} kept, sum {sum(kept)}")
    seed = 1474
    def nxt():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536
    check = total = 0
    for _ in range(2000):
        length = 1 + nxt() % 40
        head = [nxt() % 100 for _ in range(length)]
        m = 1 + nxt() % 5
        n = 1 + nxt() % 5
        got = delete_nodes(head, m, n)
        total += len(got)
        for x in got:
            check = (check * 131 + x + 1) % 1000000007
        check = (check * 131 + 7) % 1000000007
    print(f"2000 random cases: {total} kept in all, checksum {check}")

if __name__ == "__main__":
    main()
