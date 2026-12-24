// LeetCode #3501 bench -- C: the star arm (zero
// groups plus a sparse table over adjacent pair
// sums; edge pairs scored with clipped lengths,
// interior pairs by O(1) range-max) on 50 random
// cases of length 10000 with 10000 random
// queries each, from the LCG (seed 3501: bits
// first, then l/r per query, stored as flat l, r
// pairs). Generation is inside the timed region.
// The checksum folds in every answer.
#include <stdio.h>

#define N 10000
#define Q 10000

static char s[N];
static long long queries[2 * Q];
static long long starts[N], lens[N], gid[N];
static long long logs_[N + 1];
static long long st[14][N];

static long long llmax(long long a, long long b) {
    return a > b ? a : b;
}

static long long max_active_sections(void) {
    long long ones = 0;
    long long m = 0;
    for (int i = 0; i < N; i++) {
        if (s[i] == '1') {
            ones++;
        } else if (i > 0 && s[i - 1] == '0') {
            lens[m - 1]++;
        } else {
            starts[m] = i;
            lens[m] = 1;
            m++;
        }
        gid[i] = m - 1;
    }
    logs_[0] = logs_[1] = 0;
    for (long long i = 2; i <= m; i++)
        logs_[i] = logs_[i / 2] + 1;
    if (m >= 2) {
        for (long long p = 0; p < m - 1; p++)
            st[0][p] = lens[p] + lens[p + 1];
        for (int k = 1; (1LL << k) <= m - 1; k++) {
            long long half = 1LL << (k - 1);
            for (long long p = 0; p < m - (1LL << k); p++)
                st[k][p] = llmax(st[k - 1][p], st[k - 1][p + half]);
        }
    }
    long long check = 0;
    for (int qi = 0; qi < 2 * Q; qi += 2) {
        long long l = queries[qi];
        long long r = queries[qi + 1];
        long long gl = s[l] == '0' ? gid[l] : gid[l] + 1;
        long long gr = gid[r];
        long long answer = ones;
        if (gr - gl >= 1) {
            long long left_len = s[l] == '0'
                ? starts[gl] + lens[gl] - l : lens[gl];
            long long right_len = s[r] == '0'
                ? r - starts[gr] + 1 : lens[gr];
            long long gain = left_len
                + (gr == gl + 1 ? right_len : lens[gl + 1]);
            if (gr - 1 > gl)
                gain = llmax(gain, lens[gr - 1] + right_len);
            long long lo = gl + 1, hi = gr - 2;
            if (lo <= hi) {
                long long k = logs_[hi - lo + 1];
                gain = llmax(gain, llmax(st[k][lo],
                    st[k][hi - (1LL << k) + 1]));
            }
            answer = ones + gain;
        }
        check = (check * 131 + answer) % 1000000007;
    }
    return check;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3501;
    long long check = 0;
    for (int c = 0; c < 50; c++) {
        for (int i = 0; i < N; i++)
            s[i] = next_random(&seed) % 2 == 0 ? '0' : '1';
        for (int q = 0; q < Q; q++) {
            long long l = next_random(&seed) % N;
            long long r = l + next_random(&seed) % (N - l);
            queries[2 * q] = l;
            queries[2 * q + 1] = r;
        }
        check = (check * 131 + max_active_sections()) % 1000000007;
    }
    printf("50 random cases: checksum %lld\n", check);
    return 0;
}
