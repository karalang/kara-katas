#!/usr/bin/env python3
# LeetCode #3433 bench -- Python: the star arm
# (sort by timestamp with OFFLINE first at ties, a
# return-time array, a lazy ALL counter, HERE
# scanning return times) on 100 queries from the
# LCG, each 50 users and 1000 events generated in
# nondecreasing time with OFFLINE only for a user
# online then. The checksum folds in every count.
# Generation is inside the timed region.


def count_mentions_per_user(number_of_users, events):
    ev = sorted(
        events, key=lambda e: (int(e[1]), 0 if e[0] == "OFFLINE" else 1)
    )
    ans = [0] * number_of_users
    back = [0] * number_of_users
    all_lazy = 0
    for kind, ts, payload in ev:
        t = int(ts)
        if kind == "OFFLINE":
            back[int(payload)] = t + 60
        else:
            for tok in payload.split(" "):
                if tok == "ALL":
                    all_lazy += 1
                elif tok == "HERE":
                    for i in range(number_of_users):
                        if back[i] <= t:
                            ans[i] += 1
                else:
                    ans[int(tok[2:])] += 1
    return [x + all_lazy for x in ans]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def gen_case(seed, users, n_events):
    ev = []
    back = [0] * users
    t = 0
    for _i in range(n_events):
        seed, r = next_random(seed)
        t += r % 30
        seed, r = next_random(seed)
        kind = r % 4
        seed, r = next_random(seed)
        cand = r % users
        seed, r = next_random(seed)
        mtype = r % 3
        seed, r = next_random(seed)
        k = 1 + r % 3
        toks_all = []
        for _j in range(3):
            seed, r = next_random(seed)
            toks_all.append(r % users)
        if kind == 0 and back[cand] <= t:
            ev.append(["OFFLINE", str(t), str(cand)])
            back[cand] = t + 60
        else:
            if mtype == 0:
                mentions = "ALL"
            elif mtype == 1:
                mentions = "HERE"
            else:
                mentions = " ".join(f"id{toks_all[j]}" for j in range(k))
            ev.append(["MESSAGE", str(t), mentions])
    return seed, ev


def main():
    seed = 3433
    check = 0
    for _q in range(100):
        seed, ev = gen_case(seed, 50, 1000)
        ans = count_mentions_per_user(50, ev)
        for x in ans:
            check = (check * 131 + x + 1) % 1000000007
    print(f"100 queries: checksum {check}")


if __name__ == "__main__":
    main()
