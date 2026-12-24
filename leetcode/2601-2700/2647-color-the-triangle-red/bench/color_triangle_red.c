/* LeetCode #2647 bench -- C mirror of the star arm on
 * 16 triangles of side 800..1000 from the LCG at seed
 * 2647, folded into the same checksum. Coordinates are
 * packed into one int64 as row * 4096 + position and
 * emitted in row order. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t fold(int64_t check, int64_t got) {
    return (check * 131 + got) % 1000000007;
}

int main(void) {
    int64_t seed = 2647;
    int64_t check = 0;
    int64_t cap = 300000;
    int64_t *ans = malloc((size_t)cap * sizeof(int64_t));
    if (!ans) return 1;
    for (int t = 0; t < 16; t++) {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        int64_t n = seed / 65536 % 201 + 800;
        int64_t len = 0;
        ans[len++] = 1 * 4096 + 1;
        for (int64_t i = 2; i <= n; i++) {
            int64_t phase = (n - i) % 4;
            if (phase == 0) {
                for (int64_t j = 1; j <= 2 * i - 1; j += 2)
                    ans[len++] = i * 4096 + j;
            } else if (phase == 1) {
                ans[len++] = i * 4096 + 2;
            } else if (phase == 2) {
                for (int64_t j = 3; j <= 2 * i - 1; j += 2)
                    ans[len++] = i * 4096 + j;
            } else {
                ans[len++] = i * 4096 + 1;
            }
        }
        check = fold(fold(check, n), len);
        for (int64_t k = 0; k < len; k++)
            check = fold(fold(check, ans[k] / 4096),
                         ans[k] % 4096);
    }
    printf("16 random cases: checksum %lld\n",
           (long long)check);
    free(ans);
    return 0;
}
