/*
 * Bench for LeetCode #3607: the
 * star arm on 3 cases generated in
 * the loop. Each case has c =
 * 20000 stations, 40000
 * connections and 100000 queries
 * drawn from the LCG seeded 3607
 * -- state = (state * 1103515245
 * + 12345) % 2147483648, draw =
 * state / 65536 -- continuing
 * across cases. Each connection
 * is [1 + draw % c, 1 + draw % c]
 * and each query is
 * [1 + draw % 2, 1 + draw % c],
 * so about half the queries take
 * a station offline and the rest
 * ask. Generation is inside the
 * timed region for every
 * implementation. The sink folds
 * every answer as check =
 * (check * 131 + ans + 1) %
 * 1000000007, the +1 keeping -1
 * nonnegative, and prints
 * "3 cases: checksum N".
 */

#include <stdio.h>
#include <string.h>

typedef long long i64;

#define C 20000
#define NCONN 40000
#define NQUERY 100000

static i64 connections[NCONN][2];
static i64 queries[NQUERY][2];
static i64 ans[NQUERY];
static i64 parent[C + 1];
static i64 comp_size[C + 1];
static i64 members[C];
static i64 start[C + 2];
static i64 fill_at[C + 1];
static i64 ptr[C + 1];
static unsigned char online[C + 1];

static i64 star_find(i64 x0) {
    i64 root = x0;
    while (parent[root] != root) {
        root = parent[root];
    }
    i64 x = x0;
    while (parent[x] != root) {
        i64 next = parent[x];
        parent[x] = root;
        x = next;
    }
    return root;
}

/* The member lists are one flat
 * array: start[r]..start[r + 1]
 * holds root r's members in
 * increasing id order, and ptr[r]
 * is the lazy pointer into it. */
static i64 process_queries(i64 c) {
    i64 n = c < 0 ? 0 : c;
    for (i64 i = 0; i < n + 1; i++) {
        parent[i] = i;
        comp_size[i] = 1;
        start[i] = 0;
        online[i] = 1;
    }
    start[n + 1] = 0;
    for (i64 e = 0; e < NCONN; e++) {
        i64 a = connections[e][0];
        i64 b = connections[e][1];
        if (a < 1 || a > n || b < 1
                || b > n || a == b) {
            continue;
        }
        i64 ra = star_find(a);
        i64 rb = star_find(b);
        if (ra == rb) continue;
        if (comp_size[ra] < comp_size[rb]) {
            i64 tmp = ra;
            ra = rb;
            rb = tmp;
        }
        parent[rb] = ra;
        comp_size[ra] += comp_size[rb];
    }
    for (i64 x = 1; x < n + 1; x++) {
        start[star_find(x) + 1]++;
    }
    for (i64 r = 0; r < n + 1; r++) {
        start[r + 1] += start[r];
        fill_at[r] = start[r];
        ptr[r] = start[r];
    }
    for (i64 x = 1; x < n + 1; x++) {
        members[fill_at[star_find(x)]++] = x;
    }
    i64 out = 0;
    for (i64 q = 0; q < NQUERY; q++) {
        i64 typ = queries[q][0];
        i64 x = queries[q][1];
        if (x < 1 || x > n) {
            if (typ == 1) ans[out++] = -1;
            continue;
        }
        if (typ == 2) {
            online[x] = 0;
        } else if (typ == 1) {
            if (online[x]) {
                ans[out++] = x;
            } else {
                i64 root = star_find(x);
                while (ptr[root] < start[root + 1]
                        && !online[members[
                            ptr[root]]]) {
                    ptr[root]++;
                }
                if (ptr[root] < start[root + 1]) {
                    ans[out++] =
                        members[ptr[root]];
                } else {
                    ans[out++] = -1;
                }
            }
        }
    }
    return out;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    return *state / 65536;
}

int main(void) {
    i64 c = C;
    i64 state = 3607;
    i64 check = 0;
    for (i64 tc = 0; tc < 3; tc++) {
        for (i64 i = 0; i < NCONN; i++) {
            connections[i][0] =
                1 + next_random(&state) % c;
            connections[i][1] =
                1 + next_random(&state) % c;
        }
        for (i64 i = 0; i < NQUERY; i++) {
            queries[i][0] =
                1 + next_random(&state) % 2;
            queries[i][1] =
                1 + next_random(&state) % c;
        }
        i64 out = process_queries(c);
        for (i64 i = 0; i < out; i++) {
            check = (check * 131 + ans[i] + 1)
                % 1000000007;
        }
    }
    printf("3 cases: checksum %lld\n", check);
    return 0;
}
