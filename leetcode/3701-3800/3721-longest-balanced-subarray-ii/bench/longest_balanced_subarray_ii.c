/* Bench for LeetCode #3721: the star
 * arm on 20 cases generated in the
 * loop, each 10000 values in 1..100000
 * from the LCG seeded 3721 (state =
 * (state * 1103515245 + 12345) %
 * 2147483648, draw = state / 65536),
 * continuing across cases. Each case
 * sweeps the right end over a lazy
 * segment tree on the left ends
 * (static min/max/lazy arrays, reset
 * per case), applying the
 * last-occurrence range add (+1 odd,
 * -1 even on prev < l <= r, prev from a
 * direct-indexed last-seen table over
 * the value range) and finding the
 * earliest zero balance; generation is
 * inside the timed region for every
 * implementation. The sink folds each
 * answer with fold(check, ans) =
 * (check * 131 + ans) % 1000000007 and
 * prints "20 cases: checksum N". */

#include <stdio.h>
#include <string.h>

#define N 10000
#define MAXV 100000

static long long mn[4 * N + 4];
static long long mx[4 * N + 4];
static long long lz[4 * N + 4];
static long long last[MAXV + 1];

static void seg_apply(long long node,
                      long long delta) {
    mn[node] += delta;
    mx[node] += delta;
    lz[node] += delta;
}

static void seg_push(long long node) {
    if (lz[node] != 0) {
        seg_apply(node * 2, lz[node]);
        seg_apply(node * 2 + 1, lz[node]);
        lz[node] = 0;
    }
}

static void seg_add(long long node,
                    long long nl,
                    long long nr,
                    long long ql,
                    long long qr,
                    long long delta) {
    if (qr < nl || nr < ql) return;
    if (ql <= nl && nr <= qr) {
        seg_apply(node, delta);
        return;
    }
    seg_push(node);
    long long mid = (nl + nr) / 2;
    seg_add(node * 2, nl, mid, ql, qr,
            delta);
    seg_add(node * 2 + 1, mid + 1, nr,
            ql, qr, delta);
    mn[node] = mn[node * 2]
        < mn[node * 2 + 1]
        ? mn[node * 2] : mn[node * 2 + 1];
    mx[node] = mx[node * 2]
        > mx[node * 2 + 1]
        ? mx[node * 2] : mx[node * 2 + 1];
}

static long long seg_find(long long node,
                          long long nl,
                          long long nr,
                          long long ql,
                          long long qr) {
    if (qr < nl || nr < ql
            || mn[node] > 0
            || mx[node] < 0)
        return -1;
    if (nl == nr) return nl;
    seg_push(node);
    long long mid = (nl + nr) / 2;
    long long left = seg_find(
        node * 2, nl, mid, ql, qr);
    if (left != -1) return left;
    return seg_find(node * 2 + 1,
                    mid + 1, nr, ql, qr);
}

static long long longest_balanced_subarray(
        long long *nums) {
    memset(mn, 0, sizeof(mn));
    memset(mx, 0, sizeof(mx));
    memset(lz, 0, sizeof(lz));
    for (int v = 0; v <= MAXV; v++)
        last[v] = -1;
    long long ans = 0;
    for (long long r = 0; r < N; r++) {
        long long x = nums[r];
        long long prev = last[x];
        long long delta = x % 2 != 0 ? 1 : -1;
        seg_add(1, 0, N - 1, prev + 1, r,
                delta);
        last[x] = r;
        long long l = seg_find(1, 0, N - 1,
                               0, r);
        if (l != -1 && r - l + 1 > ans)
            ans = r - l + 1;
    }
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3721;
    long long check = 0;
    static long long nums[N];
    for (int c = 0; c < 20; c++) {
        for (int t = 0; t < N; t++)
            nums[t] = 1
                + next_random(&seed) % MAXV;
        check = (check * 131
            + longest_balanced_subarray(nums))
            % 1000000007LL;
    }
    printf("20 cases: checksum %lld\n", check);
    return 0;
}
