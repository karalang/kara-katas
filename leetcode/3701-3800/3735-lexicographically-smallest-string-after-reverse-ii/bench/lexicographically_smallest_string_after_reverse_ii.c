/* Bench for LeetCode #3735: the star
 * arm on 200 cases generated in the
 * loop, each a string of length 1000
 * over 'a'..'z' from the LCG seeded
 * 3735 (state = (state * 1103515245 +
 * 12345) % 2147483648, draw = state /
 * 65536), continuing across cases.
 * Generation is inside the timed region
 * for every implementation. The sink
 * folds each answer string with fold_str
 * (fold(check, len), then fold(acc, code)
 * per character, fold(c, v) = (c * 131 +
 * v) % 1000000007) and prints "200
 * cases: checksum N". */

#include <stdio.h>

#define N 1000

typedef unsigned long long u64;

static char sc[N];
static char tc[N];
static u64 spref[N + 1];
static u64 tpref[N + 1];
static u64 pow131[N + 1];

static void hash_prefix(const char *chars,
                        u64 *pref) {
    pref[0] = 0;
    for (int i = 0; i < N; i++)
        pref[i + 1] = pref[i] * 131
            + (u64)(chars[i] - 96);
}

static u64 seg_hash(int src, int start,
                    int len) {
    const u64 *pref = src == 0 ? spref : tpref;
    return pref[start + len]
        - pref[start] * pow131[len];
}

static void cand_segments(int kind, int param,
                          int seg[6]) {
    if (kind == 0) {
        seg[0] = 1; seg[1] = N - param;
        seg[2] = param;
        seg[3] = 0; seg[4] = param;
        seg[5] = N - param;
    } else {
        seg[0] = 0; seg[1] = 0;
        seg[2] = param;
        seg[3] = 1; seg[4] = 0;
        seg[5] = N - param;
    }
}

static u64 cand_hash(int kind, int param,
                     int total) {
    int seg[6];
    cand_segments(kind, param, seg);
    if (total <= seg[2])
        return seg_hash(seg[0], seg[1], total);
    return seg_hash(seg[0], seg[1], seg[2])
            * pow131[total - seg[2]]
        + seg_hash(seg[3], seg[4],
                   total - seg[2]);
}

static char cand_char(int kind, int param,
                      int pos) {
    int seg[6];
    cand_segments(kind, param, seg);
    if (pos < seg[2])
        return seg[0] == 0
            ? sc[seg[1] + pos]
            : tc[seg[1] + pos];
    return seg[3] == 0
        ? sc[seg[4] + pos - seg[2]]
        : tc[seg[4] + pos - seg[2]];
}

static int cand_less(int kind, int param,
                     int best_kind,
                     int best_param) {
    int lo = 0, hi = N;
    while (lo < hi) {
        int mid = (lo + hi + 1) / 2;
        if (cand_hash(kind, param, mid)
                == cand_hash(best_kind,
                             best_param, mid))
            lo = mid;
        else
            hi = mid - 1;
    }
    if (lo == N) return 0;
    return cand_char(kind, param, lo)
        < cand_char(best_kind, best_param, lo);
}

static int lex_smallest(char *out) {
    for (int i = 0; i < N; i++)
        tc[i] = sc[N - 1 - i];
    pow131[0] = 1;
    for (int i = 0; i < N; i++)
        pow131[i + 1] = pow131[i] * 131;
    hash_prefix(sc, spref);
    hash_prefix(tc, tpref);
    int best_kind = 0, best_param = 1;
    for (int k = 1; k <= N; k++) {
        if (cand_less(0, k, best_kind,
                      best_param)) {
            best_kind = 0;
            best_param = k;
        }
    }
    for (int p = 0; p < N; p++) {
        if (cand_less(1, p, best_kind,
                      best_param)) {
            best_kind = 1;
            best_param = p;
        }
    }
    int seg[6];
    cand_segments(best_kind, best_param, seg);
    int len = 0;
    for (int i = 0; i < seg[2]; i++)
        out[len++] = seg[0] == 0
            ? sc[seg[1] + i] : tc[seg[1] + i];
    for (int i = 0; i < seg[5]; i++)
        out[len++] = seg[3] == 0
            ? sc[seg[4] + i] : tc[seg[4] + i];
    return len;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3735;
    long long check = 0;
    char ans[N];
    for (int c = 0; c < 200; c++) {
        for (int i = 0; i < N; i++)
            sc[i] = (char)('a'
                + next_random(&seed) % 26);
        int len = lex_smallest(ans);
        check = (check * 131 + len)
            % 1000000007LL;
        for (int i = 0; i < len; i++)
            check = (check * 131 + ans[i])
                % 1000000007LL;
    }
    printf("200 cases: checksum %lld\n",
           check);
    return 0;
}
