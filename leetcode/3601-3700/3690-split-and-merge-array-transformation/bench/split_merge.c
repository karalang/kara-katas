/*
 * Bench for LeetCode #3690: the star arm on
 * 1000 cases generated in the loop. The LCG
 * seeded 3690 -- state = (state * 1103515245
 * + 12345) % 2147483648, each draw state /
 * 65536 after one step -- continues across
 * cases, and each case is two independent
 * Fisher-Yates shuffles of [0, 1, 2, 3, 4, 5]
 * (the n = 6 ceiling; the values are just
 * labels), j uniform in 0..i for i from 5
 * down to 1. Each case runs the star BFS --
 * a queue of states, leftward moves only --
 * with the visited set as a boolean array
 * indexed by the state's base-6 code, C
 * having no hash set of arrays; the answer
 * x folds into the sink as check = (check *
 * 131 + x) % 1000000007. Generation is
 * inside the timed region for every
 * implementation. Prints "1000 cases:
 * checksum N".
 *
 */

#include <stdio.h>
#include <string.h>

typedef long long i64;

static i64 code_of(const i64 s[6]) {
    i64 code = 0;
    i64 place = 1;
    for (i64 i = 0; i < 6; i++) {
        code += s[i] * place;
        place *= 6;
    }
    return code;
}

static i64 split_merge(const i64 nums1[6],
                       const i64 nums2[6]) {
    if (memcmp(nums1, nums2,
               6 * sizeof(i64)) == 0)
        return 0;
    static unsigned char visited[46656];
    memset(visited, 0, sizeof(visited));
    static i64 queue[720][6];
    static i64 dist[720];
    i64 head = 0;
    i64 tail = 0;
    memcpy(queue[tail], nums1, 6 * sizeof(i64));
    dist[tail] = 0;
    tail++;
    visited[code_of(nums1)] = 1;
    while (head < tail) {
        i64 cur[6];
        memcpy(cur, queue[head], 6 * sizeof(i64));
        i64 d = dist[head];
        head++;
        for (i64 l = 0; l < 6; l++) {
            for (i64 r = l; r < 6; r++) {
                for (i64 p = 0; p < l; p++) {
                    i64 next[6];
                    i64 at = 0;
                    for (i64 i = 0; i < p; i++)
                        next[at++] = cur[i];
                    for (i64 i = l; i <= r; i++)
                        next[at++] = cur[i];
                    for (i64 i = p; i < l; i++)
                        next[at++] = cur[i];
                    for (i64 i = r + 1; i < 6; i++)
                        next[at++] = cur[i];
                    if (memcmp(next, nums2,
                               6 * sizeof(i64))
                            == 0)
                        return d + 1;
                    i64 code = code_of(next);
                    if (!visited[code]) {
                        visited[code] = 1;
                        memcpy(queue[tail], next,
                               6 * sizeof(i64));
                        dist[tail] = d + 1;
                        tail++;
                    }
                }
            }
        }
    }
    return -1;
}

static i64 next_random(i64 *seed) {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    return *seed / 65536;
}

static void shuffled(i64 *seed, i64 out[6]) {
    for (i64 i = 0; i < 6; i++)
        out[i] = i;
    for (i64 i = 5; i > 0; i--) {
        i64 j = next_random(seed) % (i + 1);
        i64 tmp = out[i];
        out[i] = out[j];
        out[j] = tmp;
    }
}

int main(void) {
    i64 seed = 3690;
    i64 check = 0;
    for (i64 c = 0; c < 1000; c++) {
        i64 a[6];
        i64 b[6];
        shuffled(&seed, a);
        shuffled(&seed, b);
        i64 ans = split_merge(a, b);
        check = (check * 131 + ans)
            % 1000000007;
    }
    printf("1000 cases: checksum %lld\n", check);
    return 0;
}
