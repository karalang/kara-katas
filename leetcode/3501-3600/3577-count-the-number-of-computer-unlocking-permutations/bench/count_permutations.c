/* Bench for LeetCode #3577: the star arm
 * on 50 cases of n = 100000, generated in
 * the loop from the LCG (seed 3577,
 * continuing across cases):
 * complexity[0] = 1 and each tail value
 * is 2 + draw % 1000000, so every case is
 * unblocked and the scan plus the
 * (n - 1)! factorial loop both run in
 * full. Generation is inside the timed
 * region for every implementation. The
 * sink folds every answer as check =
 * (check * 131 + got % 1000000007) %
 * 1000000007 and prints "50 cases:
 * checksum N". */

#include <stdio.h>
#include <stdlib.h>

typedef long long i64;

static i64 count_permutations(const i64 *complexity, i64 n) {
    for (i64 i = 1; i < n; i++) {
        if (complexity[i] <= complexity[0]) {
            return 0;
        }
    }
    i64 ans = 1;
    for (i64 i = 2; i < n; i++) {
        ans = ans * i % 1000000007LL;
    }
    return ans;
}

static i64 next_random(i64 *seed) {
    *seed = (*seed * 1103515245LL + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    i64 seed = 3577;
    i64 check = 0;
    i64 *complexity = malloc(sizeof(i64) * 100000);
    for (int c = 0; c < 50; c++) {
        complexity[0] = 1;
        for (int i = 1; i < 100000; i++) {
            complexity[i] = 2 + next_random(&seed) % 1000000LL;
        }
        i64 got = count_permutations(complexity, 100000);
        check = (check * 131 + got % 1000000007LL) % 1000000007LL;
    }
    free(complexity);
    printf("50 cases: checksum %lld\n", check);
    return 0;
}
