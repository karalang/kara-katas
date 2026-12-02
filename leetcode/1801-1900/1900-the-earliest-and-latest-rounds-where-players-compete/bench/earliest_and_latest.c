// LeetCode #1900: The Earliest and Latest Rounds Where Players Compete --
// the bench in C: the ★ arm over 73080 calls, twenty times the number of
// inputs the constraints allow, every input listed once and each call's
// drawn from the checksum so far. The memo is an array stamped with each
// call's number where the others use a hash map.
#include <stdint.h>
#include <stdio.h>

typedef struct { int64_t x, y; } Pair;

static int64_t next_rounds(int64_t n, int64_t a, int64_t b, Pair *out) {
    Pair reach[900], next[900];
    int64_t count = 1;
    reach[0] = (Pair){0, 0};
    for (int64_t p = 1; p <= n / 2; p++) {
        int64_t q = n + 1 - p;
        if (p == a || p == b || q == a || q == b)
            continue;
        int64_t m = 0;
        for (int64_t k = 0; k < count; k++) {
            int64_t ws[2] = {p, q};
            for (int t = 0; t < 2; t++) {
                int64_t w = ws[t];
                Pair pair = reach[k];
                if (w < a)
                    pair.x++;
                else if (w < b)
                    pair.y++;
                int found = 0;
                for (int64_t u = 0; u < m; u++)
                    if (next[u].x == pair.x && next[u].y == pair.y) {
                        found = 1;
                        break;
                    }
                if (!found)
                    next[m++] = pair;
            }
        }
        for (int64_t k = 0; k < m; k++)
            reach[k] = next[k];
        count = m;
    }
    if (n % 2 == 1) {
        int64_t c = (n + 1) / 2;
        if (c != a && c != b)
            for (int64_t k = 0; k < count; k++) {
                if (c < a)
                    reach[k].x++;
                else if (c < b)
                    reach[k].y++;
            }
    }
    for (int64_t k = 0; k < count; k++)
        out[k] = (Pair){reach[k].x + 1, reach[k].x + reach[k].y + 2};
    return count;
}

static int64_t stamp[29][29][29];
static Pair memo[29][29][29];
static int64_t call_id;

static Pair rounds(int64_t n, int64_t a, int64_t b) {
    if (a + b == n + 1)
        return (Pair){1, 1};
    if (stamp[n][a][b] == call_id)
        return memo[n][a][b];
    Pair nexts[900];
    int64_t count = next_rounds(n, a, b, nexts);
    int64_t earliest = INT64_MAX, latest = 0;
    for (int64_t k = 0; k < count; k++) {
        Pair r = rounds((n + 1) / 2, nexts[k].x, nexts[k].y);
        if (r.x + 1 < earliest)
            earliest = r.x + 1;
        if (r.y + 1 > latest)
            latest = r.y + 1;
    }
    stamp[n][a][b] = call_id;
    memo[n][a][b] = (Pair){earliest, latest};
    return memo[n][a][b];
}

int main(void) {
    int64_t inputs[3654][3];
    int64_t count = 0;
    for (int64_t n = 2; n < 29; n++)
        for (int64_t a = 1; a < n; a++)
            for (int64_t b = a + 1; b <= n; b++) {
                inputs[count][0] = n;
                inputs[count][1] = a;
                inputs[count][2] = b;
                count++;
            }
    int64_t check = 0;
    for (int64_t call = 0; call < 73080; call++) {
        int64_t *in = inputs[(check * 7 + call) % count];
        call_id = call + 1;
        Pair r = rounds(in[0], in[1], in[2]);
        check = (check * 31 + r.x * 7 + r.y) % 1000000007;
    }
    printf("73080 calls: checksum %lld\n", (long long)check);
    return 0;
}
