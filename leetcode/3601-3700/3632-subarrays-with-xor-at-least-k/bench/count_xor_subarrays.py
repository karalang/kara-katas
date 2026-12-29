#!/usr/bin/env python3
# Bench for LeetCode #3632: the star
# arm on 10 queries, each an array of
# 20000 values (a fifth of the
# constraint ceiling, scaled down
# because the trie walk is 62 node
# steps per element) generated in the
# loop from the LCG seeded 3632 --
# state = (state * 1103515245 + 12345)
# % 2147483648, draw = state / 65536
# -- continuing across queries. Each
# query first draws its k, then its
# values, every one of them (draw *
# 32768 + draw) % 1000000000 from two
# draws, so k and the values span the
# full constraint range. Generation is
# inside the timed region for every
# implementation. The sink folds every
# answer as check = (check * 131 + got
# % 1000000007) % 1000000007, reducing
# got first because answers run near
# 10^8, and prints "10 cases: checksum
# N".


def trie_insert(child0, child1, cnt, value):
    node = 0
    cnt[node] += 1
    for b in range(30, -1, -1):
        bit = (value >> b) & 1
        if bit == 0:
            if child0[node] == -1:
                child0[node] = len(cnt)
                child0.append(-1)
                child1.append(-1)
                cnt.append(0)
            node = child0[node]
        else:
            if child1[node] == -1:
                child1[node] = len(cnt)
                child0.append(-1)
                child1.append(-1)
                cnt.append(0)
            node = child1[node]
        cnt[node] += 1


def trie_query(child0, child1, cnt, pref, k):
    node = 0
    total = 0
    for b in range(30, -1, -1):
        if node == -1:
            break
        pb = (pref >> b) & 1
        kb = (k >> b) & 1
        if kb == 0:
            greater = (child1[node] if pb == 0
                       else child0[node])
            if greater != -1:
                total += cnt[greater]
            node = (child0[node] if pb == 0
                    else child1[node])
        else:
            node = (child1[node] if pb == 0
                    else child0[node])
    if node != -1:
        total += cnt[node]
    return total


def count_xor_subarrays(nums, k):
    child0 = [-1]
    child1 = [-1]
    cnt = [0]
    trie_insert(child0, child1, cnt, 0)
    pref = 0
    ans = 0
    for v in nums:
        pref = pref ^ v
        ans += trie_query(child0, child1,
                          cnt, pref, k)
        trie_insert(child0, child1, cnt, pref)
    return ans


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536

    def draw_value(self):
        hi = self.next()
        lo = self.next()
        return (hi * 32768 + lo) % 1000000000


def main():
    rng = Lcg(3632)
    check = 0
    for _q in range(10):
        k = rng.draw_value()
        nums = [rng.draw_value()
                for _i in range(20000)]
        check = (check * 131
                 + count_xor_subarrays(nums, k)
                 % 1000000007) % 1000000007
    print(f"10 cases: checksum {check}")


if __name__ == "__main__":
    main()
