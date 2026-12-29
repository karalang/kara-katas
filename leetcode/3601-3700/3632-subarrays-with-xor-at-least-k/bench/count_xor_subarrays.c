/*
 * Bench for LeetCode #3632: the star
 * arm on 10 queries, each an array of
 * 20000 values (a fifth of the
 * constraint ceiling, scaled down
 * because the trie walk is 62 node
 * steps per element) generated in the
 * loop from the LCG seeded 3632 --
 * state = (state * 1103515245 +
 * 12345) % 2147483648, draw = state /
 * 65536 -- continuing across queries.
 * Each query first draws its k, then
 * its values, every one of them (draw
 * * 32768 + draw) % 1000000000 from
 * two draws, so k and the values span
 * the full constraint range.
 * Generation is inside the timed
 * region for every implementation.
 * The sink folds every answer as
 * check = (check * 131 + got %
 * 1000000007) % 1000000007, reducing
 * got first because answers run near
 * 10^8, and prints "10 cases:
 * checksum N".
 */

#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

typedef int64_t i64;

static void trie_insert(i64 *child0,
        i64 *child1, i64 *cnt,
        i64 *nodes, i64 value) {
    i64 node = 0;
    cnt[node] += 1;
    for (i64 b = 30; b >= 0; b--) {
        i64 bit = (value >> b) & 1;
        if (bit == 0) {
            if (child0[node] == -1) {
                child0[node] = *nodes;
                child0[*nodes] = -1;
                child1[*nodes] = -1;
                cnt[*nodes] = 0;
                *nodes += 1;
            }
            node = child0[node];
        } else {
            if (child1[node] == -1) {
                child1[node] = *nodes;
                child0[*nodes] = -1;
                child1[*nodes] = -1;
                cnt[*nodes] = 0;
                *nodes += 1;
            }
            node = child1[node];
        }
        cnt[node] += 1;
    }
}

static i64 trie_query(const i64 *child0,
        const i64 *child1, const i64 *cnt,
        i64 pref, i64 k) {
    i64 node = 0;
    i64 total = 0;
    for (i64 b = 30; b >= 0 && node != -1;
            b--) {
        i64 pb = (pref >> b) & 1;
        i64 kb = (k >> b) & 1;
        if (kb == 0) {
            i64 greater = pb == 0
                ? child1[node] : child0[node];
            if (greater != -1) {
                total += cnt[greater];
            }
            node = pb == 0
                ? child0[node] : child1[node];
        } else {
            node = pb == 0
                ? child1[node] : child0[node];
        }
    }
    if (node != -1) {
        total += cnt[node];
    }
    return total;
}

static i64 count_xor_subarrays(
        const i64 *nums, i64 n, i64 k) {
    /* At most 31 nodes per prefix. */
    i64 cap = 31 * (n + 1) + 1;
    i64 *child0 = malloc(cap * sizeof(i64));
    i64 *child1 = malloc(cap * sizeof(i64));
    i64 *cnt = malloc(cap * sizeof(i64));
    child0[0] = -1;
    child1[0] = -1;
    cnt[0] = 0;
    i64 nodes = 1;
    trie_insert(child0, child1, cnt,
        &nodes, 0);
    i64 pref = 0;
    i64 ans = 0;
    for (i64 i = 0; i < n; i++) {
        pref = pref ^ nums[i];
        ans += trie_query(child0, child1,
            cnt, pref, k);
        trie_insert(child0, child1, cnt,
            &nodes, pref);
    }
    free(child0);
    free(child1);
    free(cnt);
    return ans;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245LL + 12345)
        % 2147483648LL;
    return *state / 65536;
}

static i64 draw_value(i64 *state) {
    i64 hi = next_random(state);
    i64 lo = next_random(state);
    return (hi * 32768 + lo) % 1000000000LL;
}

int main(void) {
    i64 *nums = malloc(20000 * sizeof(i64));
    i64 state = 3632;
    i64 check = 0;
    for (int q = 0; q < 10; q++) {
        i64 k = draw_value(&state);
        for (i64 i = 0; i < 20000; i++) {
            nums[i] = draw_value(&state);
        }
        check = (check * 131
            + count_xor_subarrays(
                nums, 20000, k)
                % 1000000007LL)
            % 1000000007LL;
    }
    printf("10 cases: checksum %lld\n",
        (long long)check);
    free(nums);
    return 0;
}
