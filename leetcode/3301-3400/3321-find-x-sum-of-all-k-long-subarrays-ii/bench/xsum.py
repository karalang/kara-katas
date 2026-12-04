# LeetCode #3321 -- the bench, in Python, the same as xsum.kara: two ordered sets of (count,
# value) pairs, kept as sorted lists with bisect since Python has no
# ordered set; `top` holds the x best with their sum kept, `rest` the
# others. A value's pair is taken out before its count changes and put
# back after, and the two are rebalanced so `top` keeps the best x.
from bisect import bisect_left, insort


class Window:
    def __init__(self, x):
        self.top = []
        self.rest = []
        self.sum = 0
        self.x = x


def discard(xs, pair):
    at = bisect_left(xs, pair)
    if at < len(xs) and xs[at] == pair:
        del xs[at]
        return True
    return False


def take_out(w, pair):
    if discard(w.top, pair):
        w.sum -= pair[0] * pair[1]
    else:
        discard(w.rest, pair)


def put_in(w, pair):
    insort(w.top, pair)
    w.sum += pair[0] * pair[1]
    if len(w.top) > w.x:
        low = w.top.pop(0)
        w.sum -= low[0] * low[1]
        insort(w.rest, low)


def settle(w):
    while len(w.top) < w.x and w.rest:
        high = w.rest.pop()
        put_in(w, high)
    if w.top and w.rest:
        low, high = w.top[0], w.rest[-1]
        if high > low:
            w.top.pop(0)
            w.sum -= low[0] * low[1]
            w.rest.pop()
            insort(w.rest, low)
            put_in(w, high)


def find_x_sum(nums, k, x):
    count = {}
    w = Window(x)
    sums = []
    for i in range(len(nums)):
        v = nums[i]
        c = count.get(v, 0)
        if c > 0:
            take_out(w, (c, v))
        count[v] = c + 1
        put_in(w, (c + 1, v))
        if i >= k:
            u = nums[i - k]
            d = count[u]
            take_out(w, (d, u))
            if d > 1:
                count[u] = d - 1
                insort(w.rest, (d - 1, u))
            else:
                del count[u]
        settle(w)
        if i + 1 >= k:
            sums.append(w.sum)
    return sums


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def draw(seed, top):
    a = next_random(seed)
    b = next_random(seed)
    return 1 + (a * 32768 + b) % top


def main():
    # 12 arrays of 100000 numbers, the constraints' most, each from 1 to a
    # top of 10^9, 10^4 or 100 in turn, with k from 1 to 100000 and x from
    # 1 to the smaller of k and 1000, all drawn before any is answered
    seed = [3321]
    tops = [1000000000, 10000, 100]
    cases = []
    for i in range(12):
        top = tops[i % 3]
        nums = [draw(seed, top) for _ in range(100000)]
        k = 1 + next_random(seed) % 100000
        x = 1 + next_random(seed) % min(k, 1000)
        cases.append((nums, k, x))
    total = 0
    check = 0
    for nums, k, x in cases:
        for s in find_x_sum(nums, k, x):
            total += s
            check = (check * 31 + s) % 1000000007
    print(f"{len(cases)} arrays of 100000 numbers: sum {total}, checksum {check}")


main()
