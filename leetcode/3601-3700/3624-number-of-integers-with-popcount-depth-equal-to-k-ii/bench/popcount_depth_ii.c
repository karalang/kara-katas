/*
 * Bench for LeetCode #3624: the star
 * arm on 3 cases, each with n = 100000
 * elements and q = 100000 queries (both
 * constraint ceilings) generated in the
 * loop from the LCG seeded 3624 --
 * state = (state * 1103515245 + 12345)
 * % 2147483648, draw = state / 65536 --
 * continuing across cases. Each element
 * is pool[draw % 12] for the
 * twelve-value pool of depths 0..4 used
 * in the harness. Each query draws kind
 * = draw % 3: kind 2 is an update [2,
 * draw % n, pool[draw % 12]]; otherwise
 * a range count [1, l, r, draw % 6]
 * with l and r two draws modulo n,
 * swapped into order. Generation is
 * inside the timed region for every
 * implementation. The sink folds every
 * answer as check = (check * 131 + got)
 * % 1000000007 and prints "3 cases:
 * checksum 242435102".
 *
 * C stores the queries flat, four int64
 * per row, where the other mirrors use
 * a row per query; the generation draws
 * and the Fenwick work are the star
 * arm's.
 */

#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

typedef int64_t i64;

static i64 depth_of(i64 x) {
    if (x <= 0) {
        return -1;
    }
    i64 d = 0;
    while (x != 1) {
        x = __builtin_popcountll(
            (unsigned long long)x);
        d += 1;
    }
    return d;
}

static void bit_add(i64 *bit, i64 n, i64 k,
        i64 idx, i64 delta) {
    i64 stride = n + 2;
    for (i64 i = idx + 1; i <= n;
            i += i & -i) {
        bit[k * stride + i] += delta;
    }
}

static i64 bit_prefix(const i64 *bit, i64 n,
        i64 k, i64 idx) {
    if (idx < 0) {
        return 0;
    }
    i64 stride = n + 2;
    i64 total = 0;
    for (i64 i = idx + 1; i > 0;
            i -= i & -i) {
        total += bit[k * stride + i];
    }
    return total;
}

/* Answers are folded into *check in order;
 * the count of answers is not needed. */
static void popcount_depth_ii(
        const i64 *nums, i64 n,
        const i64 *queries, i64 q,
        i64 *depths, i64 *bit,
        i64 *check) {
    i64 stride = n + 2;
    memset(bit, 0,
        6 * (size_t)stride * sizeof(i64));
    for (i64 i = 0; i < n; i++) {
        depths[i] = depth_of(nums[i]);
        i64 d = depths[i];
        if (d >= 0 && d <= 5) {
            bit[d * stride + i + 1] += 1;
        }
    }
    for (i64 i = 1; i <= n; i++) {
        i64 j = i + (i & -i);
        if (j <= n) {
            for (i64 k = 0; k < 6; k++) {
                bit[k * stride + j] +=
                    bit[k * stride + i];
            }
        }
    }
    for (i64 t = 0; t < q; t++) {
        const i64 *row = queries + 4 * t;
        if (row[0] == 1) {
            i64 l = row[1];
            i64 r = row[2];
            i64 k = row[3];
            i64 ans = 0;
            if (k >= 0 && k <= 5 && l >= 0
                    && r < n && l <= r) {
                ans = bit_prefix(bit, n, k, r)
                    - bit_prefix(
                        bit, n, k, l - 1);
            }
            *check = (*check * 131 + ans)
                % 1000000007LL;
        } else if (row[0] == 2) {
            i64 idx = row[1];
            if (idx < 0 || idx >= n) {
                continue;
            }
            i64 old = depths[idx];
            i64 new_depth = depth_of(row[2]);
            if (old != new_depth) {
                if (old >= 0 && old <= 5) {
                    bit_add(bit, n, old,
                        idx, -1);
                }
                if (new_depth >= 0
                        && new_depth <= 5) {
                    bit_add(bit, n,
                        new_depth, idx, 1);
                }
                depths[idx] = new_depth;
            }
        }
    }
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245LL + 12345)
        % 2147483648LL;
    return *state / 65536;
}

int main(void) {
    static const i64 vals[12] = {
        1, 2, 3, 4, 7, 15, 31, 127, 255,
        1024, 1000000000000000LL,
        562949953421312LL};
    i64 *nums = malloc(100000 * sizeof(i64));
    i64 *queries =
        malloc(400000 * sizeof(i64));
    i64 *depths =
        malloc(100000 * sizeof(i64));
    i64 *bit =
        malloc(6 * 100002 * sizeof(i64));
    i64 state = 3624;
    i64 check = 0;
    for (int c = 0; c < 3; c++) {
        for (i64 i = 0; i < 100000; i++) {
            nums[i] = vals[
                next_random(&state) % 12];
        }
        for (i64 j = 0; j < 100000; j++) {
            i64 *row = queries + 4 * j;
            if (next_random(&state) % 3
                    == 2) {
                row[0] = 2;
                row[1] =
                    next_random(&state)
                        % 100000;
                row[2] = vals[
                    next_random(&state) % 12];
                row[3] = 0;
            } else {
                i64 l = next_random(&state)
                    % 100000;
                i64 r = next_random(&state)
                    % 100000;
                if (l > r) {
                    i64 tmp = l;
                    l = r;
                    r = tmp;
                }
                row[0] = 1;
                row[1] = l;
                row[2] = r;
                row[3] =
                    next_random(&state) % 6;
            }
        }
        popcount_depth_ii(nums, 100000,
            queries, 100000, depths, bit,
            &check);
    }
    printf("3 cases: checksum %lld\n",
        (long long)check);
    free(nums);
    free(queries);
    free(depths);
    free(bit);
    return 0;
}
