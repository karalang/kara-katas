/*
 * Bench for LeetCode #3636: the star
 * arm on one array of n = 4000 values
 * uniform in 1..32 and 20000 queries,
 * generated in the loop from the LCG
 * seeded 3636 -- state = (state *
 * 1103515245 + 12345) % 2147483648,
 * draw = state / 65536. The 4000 values
 * are drawn first, then each query
 * draws l uniform in 0..1999, a length
 * offset uniform in 0..999 giving r = l
 * + 1000 + offset (so lengths are
 * 1001..2000 and r <= 3998), and a
 * threshold uniform in 1..64, in that
 * order. Generation is inside the timed
 * region for every implementation. The
 * sink folds every answer as check =
 * (check * 131 + got + 1) % 1000000007
 * and prints "20000 cases: checksum N".
 * Queries are held flat (three i64 per
 * query) where the other mirrors use a
 * list of triples; the algorithm and
 * the draw order are the same.
 *
 */

#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

typedef int64_t i64;

static int cmp_i64(const void *a, const void *b) {
    i64 x = *(const i64 *)a;
    i64 y = *(const i64 *)b;
    if (x < y) {
        return -1;
    }
    if (x > y) {
        return 1;
    }
    return 0;
}

static i64 majority_count(const i64 *pos,
        i64 pos_len, i64 l, i64 r) {
    i64 lo = 0;
    i64 hi = pos_len;
    while (lo < hi) {
        i64 mid = (lo + hi) / 2;
        if (pos[mid] < l) {
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }
    i64 first = lo;
    lo = first;
    hi = pos_len;
    while (lo < hi) {
        i64 mid = (lo + hi) / 2;
        if (pos[mid] <= r) {
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }
    return lo - first;
}

static void subarray_majority(const i64 *nums,
        i64 n, const i64 *queries, i64 qn,
        i64 *out) {
    if (n == 0) {
        for (i64 i = 0; i < qn; i++) {
            out[i] = -1;
        }
        return;
    }
    i64 *sorted = malloc(n * sizeof(i64));
    i64 *values = malloc(n * sizeof(i64));
    i64 *ids = malloc(n * sizeof(i64));
    for (i64 i = 0; i < n; i++) {
        sorted[i] = nums[i];
    }
    qsort(sorted, n, sizeof(i64), cmp_i64);
    i64 m = 0;
    for (i64 i = 0; i < n; i++) {
        if (m == 0 || values[m - 1] != sorted[i]) {
            values[m++] = sorted[i];
        }
    }
    free(sorted);
    for (i64 i = 0; i < n; i++) {
        i64 lo = 0;
        i64 hi = m;
        while (lo < hi) {
            i64 mid = (lo + hi) / 2;
            if (values[mid] < nums[i]) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        ids[i] = lo;
    }
    /* Position lists in one flat array:
     * pos_start[id]..pos_start[id + 1]. */
    i64 *pos_start = calloc(m + 1, sizeof(i64));
    for (i64 i = 0; i < n; i++) {
        pos_start[ids[i] + 1]++;
    }
    for (i64 id = 0; id < m; id++) {
        pos_start[id + 1] += pos_start[id];
    }
    i64 *positions = malloc(n * sizeof(i64));
    i64 *cursor = malloc(m * sizeof(i64));
    for (i64 id = 0; id < m; id++) {
        cursor[id] = pos_start[id];
    }
    for (i64 i = 0; i < n; i++) {
        positions[cursor[ids[i]]++] = i;
    }
    free(cursor);
    i64 block = 1;
    while ((block + 1) * (block + 1) <= n) {
        block++;
    }
    i64 nb = (n + block - 1) / block;
    i64 *block_best =
        malloc(nb * nb * sizeof(i64));
    i64 *freq = malloc(m * sizeof(i64));
    for (i64 i = 0; i < nb; i++) {
        for (i64 id = 0; id < m; id++) {
            freq[id] = 0;
        }
        i64 cur = -1;
        i64 cur_freq = 0;
        for (i64 j = i; j < nb; j++) {
            i64 start = j * block;
            i64 end = start + block;
            if (end > n) {
                end = n;
            }
            for (i64 p = start; p < end; p++) {
                i64 id = ids[p];
                freq[id]++;
                if (freq[id] > cur_freq
                        || (freq[id] == cur_freq
                            && id < cur)) {
                    cur = id;
                    cur_freq = freq[id];
                }
            }
            block_best[i * nb + j] = cur;
        }
    }
    free(freq);
    i64 *seen = calloc(m, sizeof(i64));
    i64 *cand = malloc((2 * block + 1)
        * sizeof(i64));
    i64 mark = 0;
    for (i64 qi = 0; qi < qn; qi++) {
        i64 l = queries[3 * qi];
        i64 r = queries[3 * qi + 1];
        i64 threshold = queries[3 * qi + 2];
        mark++;
        i64 cand_len = 0;
        i64 bl = l / block;
        i64 br = r / block;
        if (bl == br) {
            for (i64 p = l; p < r + 1; p++) {
                i64 id = ids[p];
                if (seen[id] != mark) {
                    seen[id] = mark;
                    cand[cand_len++] = id;
                }
            }
        } else {
            i64 left_end = (bl + 1) * block;
            for (i64 p = l; p < left_end; p++) {
                i64 id = ids[p];
                if (seen[id] != mark) {
                    seen[id] = mark;
                    cand[cand_len++] = id;
                }
            }
            for (i64 p = br * block; p < r + 1;
                    p++) {
                i64 id = ids[p];
                if (seen[id] != mark) {
                    seen[id] = mark;
                    cand[cand_len++] = id;
                }
            }
            if (br - bl >= 2) {
                i64 mid = block_best[
                    (bl + 1) * nb + (br - 1)];
                if (seen[mid] != mark) {
                    seen[mid] = mark;
                    cand[cand_len++] = mid;
                }
            }
        }
        i64 best_id = -1;
        i64 best_freq = 0;
        for (i64 ci = 0; ci < cand_len; ci++) {
            i64 id = cand[ci];
            i64 f = majority_count(
                positions + pos_start[id],
                pos_start[id + 1] - pos_start[id],
                l, r);
            if (f > best_freq
                    || (f == best_freq && f > 0
                        && id < best_id)) {
                best_id = id;
                best_freq = f;
            }
        }
        if (best_freq >= threshold
                && best_id >= 0) {
            out[qi] = values[best_id];
        } else {
            out[qi] = -1;
        }
    }
    free(values);
    free(ids);
    free(pos_start);
    free(positions);
    free(block_best);
    free(seen);
    free(cand);
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245LL + 12345)
        % 2147483648LL;
    return *state / 65536;
}

int main(void) {
    static i64 nums[4000];
    static i64 queries[20000 * 3];
    static i64 ans[20000];
    i64 state = 3636;
    for (int i = 0; i < 4000; i++) {
        nums[i] = 1 + next_random(&state) % 32;
    }
    for (int q = 0; q < 20000; q++) {
        i64 l = next_random(&state) % 2000;
        i64 r = l + 1000
            + next_random(&state) % 1000;
        i64 t = 1 + next_random(&state) % 64;
        queries[3 * q] = l;
        queries[3 * q + 1] = r;
        queries[3 * q + 2] = t;
    }
    subarray_majority(nums, 4000, queries,
        20000, ans);
    i64 check = 0;
    for (int q = 0; q < 20000; q++) {
        check = (check * 131 + ans[q] + 1)
            % 1000000007LL;
    }
    printf("20000 cases: checksum %lld\n",
        (long long)check);
    return 0;
}
