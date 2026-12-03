// LeetCode #3245 -- the circle breaks wherever two neighbours share a
// colour, and between two breaks lies a run of alternating tiles; a
// run of length L holds L - s + 1 groups of size s when L >= s. The
// breaks are kept sorted, and two Fenwick trees over run lengths hold
// how many runs there are of each length and their total, so a count
// is two suffix sums. A recolouring flips at most two breaks, each
// splitting one run or joining two. With no break at all every tile
// starts a group.
// Here the breaks are a sorted array, found by binary search and
// shifted with memmove, as C has no sorted set.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define CASES 10
#define TILES 50000
#define QUERIES 50000

static int64_t seed = 3245;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

typedef struct {
    int64_t n;
    int64_t *count;
    int64_t *total;
    int64_t *breaks;
    int64_t len;
} State;

static void runs_add(State *s, int64_t len, int64_t sign) {
    for (int64_t i = len; i <= s->n; i += i & -i) {
        s->count[i] += sign;
        s->total[i] += sign * len;
    }
}

static void prefix(const State *s, int64_t len, int64_t *c, int64_t *t) {
    *c = 0;
    *t = 0;
    for (int64_t i = len; i > 0; i -= i & -i) {
        *c += s->count[i];
        *t += s->total[i];
    }
}

static int64_t groups(const State *s, int64_t size) {
    int64_t all_c, all_t, short_c, short_t;
    prefix(s, s->n, &all_c, &all_t);
    prefix(s, size - 1, &short_c, &short_t);
    return (all_t - short_t) - (size - 1) * (all_c - short_c);
}

static int64_t gap(int64_t n, int64_t from, int64_t to) {
    return from == to ? n : (to - from + n) % n;
}

static int64_t lower_bound(const State *s, int64_t p) {
    int64_t lo = 0, hi = s->len;
    while (lo < hi) {
        int64_t mid = (lo + hi) / 2;
        if (s->breaks[mid] < p) lo = mid + 1;
        else hi = mid;
    }
    return lo;
}

static void set_break(State *s, int64_t p, int on) {
    int64_t n = s->n;
    int64_t k = lower_bound(s, p);
    if (on) {
        if (s->len == 0) {
            runs_add(s, n, 1);
        } else {
            int64_t before = k > 0 ? s->breaks[k - 1] : s->breaks[s->len - 1];
            int64_t after = k < s->len ? s->breaks[k] : s->breaks[0];
            runs_add(s, gap(n, before, after), -1);
            runs_add(s, gap(n, before, p), 1);
            runs_add(s, gap(n, p, after), 1);
        }
        memmove(&s->breaks[k + 1], &s->breaks[k], sizeof(int64_t) * (s->len - k));
        s->breaks[k] = p;
        s->len++;
    } else {
        memmove(&s->breaks[k], &s->breaks[k + 1], sizeof(int64_t) * (s->len - k - 1));
        s->len--;
        if (s->len == 0) {
            runs_add(s, n, -1);
        } else {
            int64_t before = k > 0 ? s->breaks[k - 1] : s->breaks[s->len - 1];
            int64_t after = k < s->len ? s->breaks[k] : s->breaks[0];
            runs_add(s, gap(n, before, p), -1);
            runs_add(s, gap(n, p, after), -1);
            runs_add(s, gap(n, before, after), 1);
        }
    }
}

// queries are flat triples: kind, then a size, or a tile and a colour
static int64_t number_of_alternating_groups(const int64_t *colors_in, int64_t n, const int64_t (*queries)[3],
                                            int64_t count, int64_t *answer) {
    int64_t *colors = malloc(sizeof(int64_t) * n);
    memcpy(colors, colors_in, sizeof(int64_t) * n);
    State s = {n, calloc(n + 1, sizeof(int64_t)), calloc(n + 1, sizeof(int64_t)), malloc(sizeof(int64_t) * n), 0};
    for (int64_t i = 0; i < n; i++)
        if (colors[i] == colors[(i + 1) % n]) set_break(&s, i, 1);
    int64_t len = 0;
    for (int64_t k = 0; k < count; k++) {
        const int64_t *q = queries[k];
        if (q[0] == 1) {
            answer[len++] = s.len == 0 ? n : groups(&s, q[1]);
        } else {
            int64_t i = q[1], c = q[2];
            if (colors[i] != c) {
                int64_t left = (i + n - 1) % n;
                int was_left = colors[left] == colors[i];
                int was_right = colors[i] == colors[(i + 1) % n];
                colors[i] = c;
                set_break(&s, left, !was_left);
                set_break(&s, i, !was_right);
            }
        }
    }
    free(colors);
    free(s.count);
    free(s.total);
    free(s.breaks);
    return len;
}

int main(void) {
    // 10 cases of 50000 tiles and 50000 queries, the constraints' most:
    // a nearly alternating circle, a count of groups of size 3 to 202 or
    // a recolouring on a coin flip; all drawn before any is answered
    int64_t *colors[CASES];
    int64_t (*queries[CASES])[3];
    for (int c = 0; c < CASES; c++) {
        colors[c] = malloc(sizeof(int64_t) * TILES);
        for (int64_t i = 0; i < TILES; i++) colors[c][i] = (i + (next_random() % 64 == 0 ? 1 : 0)) % 2;
        queries[c] = malloc(sizeof(int64_t[3]) * QUERIES);
        for (int64_t k = 0; k < QUERIES; k++) {
            if (next_random() % 2 == 0) {
                queries[c][k][0] = 1;
                queries[c][k][1] = 3 + next_random() % 200;
                queries[c][k][2] = 0;
            } else {
                queries[c][k][0] = 2;
                queries[c][k][1] = next_random() % TILES;
                queries[c][k][2] = next_random() % 2;
            }
        }
    }
    int64_t counts = 0, total = 0, check = 0;
    int64_t *answer = malloc(sizeof(int64_t) * QUERIES);
    for (int c = 0; c < CASES; c++) {
        int64_t len = number_of_alternating_groups(colors[c], TILES, (const int64_t(*)[3])queries[c], QUERIES, answer);
        for (int64_t k = 0; k < len; k++) {
            counts++;
            total += answer[k];
            check = (check * 31 + answer[k]) % 1000000007;
        }
        free(colors[c]);
        free(queries[c]);
    }
    free(answer);
    printf("10 cases of 50000 tiles and 50000 queries: %lld counts, sum %lld, checksum %lld\n", (long long)counts,
           (long long)total, (long long)check);
    return 0;
}
