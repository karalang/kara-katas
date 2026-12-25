// LeetCode #3561 bench -- C: the star
// arm (one left-to-right stack pass,
// popping on a consecutive pair) on
// 100000 strings generated in the loop
// from the LCG (seed 3561): length
// 48..80, an alphabet size in {3, 5, 26}
// and a base letter, letters drawn as
// base plus an offset modulo the
// alphabet size (mod 26), so
// cancellations and cascades are
// frequent and the circular pair occurs.
// Generation is inside the timed region
// for every implementation. The checksum
// folds in every result as its length,
// then each letter's value 1..26, every
// step folding as check = (check * 131 +
// got % 1000000007 + 1) % 1000000007.

#include <stdio.h>
#include <string.h>

static long long fold_check(long long check,
        long long got) {
    return (check * 131 + got % 1000000007LL + 1)
        % 1000000007LL;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3561;
    long long check = 0;
    char s[128];
    char stack[128];
    for (long long c = 0; c < 100000; c++) {
        long long n = 48 + next_random(&seed) % 33;
        long long mode = next_random(&seed) % 3;
        long long alpha =
            mode == 0 ? 3 : mode == 1 ? 5 : 26;
        long long base = next_random(&seed) % 26;
        for (long long i = 0; i < n; i++) {
            long long v = (base
                + next_random(&seed) % alpha) % 26;
            s[i] = (char)(97 + v);
        }
        long long top = 0;
        for (long long i = 0; i < n; i++) {
            if (top > 0) {
                long long d =
                    stack[top - 1] - s[i];
                if (d < 0) d = -d;
                if (d == 1 || d == 25) {
                    top--;
                    continue;
                }
            }
            stack[top++] = s[i];
        }
        check = fold_check(check, top);
        for (long long i = 0; i < top; i++) {
            check = fold_check(check,
                stack[i] - 96);
        }
    }
    printf("100000 cases: checksum %lld\n", check);
    return 0;
}
