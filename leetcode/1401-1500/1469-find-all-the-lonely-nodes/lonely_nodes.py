# LeetCode #1469 mirror of the star arm.
def lonely_nodes(val, left, right):
    out = []
    if not val:
        return out
    stack = [0]
    while stack:
        node = stack.pop()
        l, r = left[node], right[node]
        if (l >= 0) != (r >= 0):
            out.append(val[l if l >= 0 else r])
        if l >= 0: stack.append(l)
        if r >= 0: stack.append(r)
    return sorted(out)

def main():
    show = lambda xs: ",".join(str(x) for x in xs)
    print(f"{show(lonely_nodes([1,2,3,4],[1,-1,-1,-1],[2,3,-1,-1]))} | "
          f"{show(lonely_nodes([7,1,4,6,5,3,2],[1,3,4,-1,-1,-1,-1],[2,-1,5,-1,-1,6,-1]))} | "
          f"{show(lonely_nodes([11,99,88,77,66,55,44,33,22],[1,3,-1,5,-1,7,-1,-1,-1],[2,-1,4,-1,6,-1,8,-1,-1]))} | "
          f"{show(lonely_nodes([5],[-1],[-1]))}")
    n = 100000
    val = [i % 1000 for i in range(n)]
    left = [2*i+1 if 2*i+1 < n else -1 for i in range(n)]
    right = [2*i+2 if 2*i+2 < n else -1 for i in range(n)]
    big = lonely_nodes(val, left, right)
    print(f"100000 nodes: {len(big)} lonely, sum {sum(big)}")
    seed = 1469
    def nxt():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536
    check = total = 0
    for _ in range(2000):
        n = 1 + nxt() % 30
        val = [nxt() % 100 for _ in range(n)]
        left = [2*i+1 if 2*i+1 < n and nxt() % 4 != 0 else -1 for i in range(n)]
        right = [2*i+2 if 2*i+2 < n and nxt() % 4 != 0 else -1 for i in range(n)]
        got = lonely_nodes(val, left, right)
        total += len(got)
        for x in got:
            check = (check * 131 + x + 1) % 1000000007
        check = (check * 131 + 7) % 1000000007
    print(f"2000 random cases: {total} lonely in all, checksum {check}")

if __name__ == "__main__":
    main()
