// LeetCode #3602 bench -- C: the star
// arm (iterative div/mod with a digit
// table: square in base 16, cube in base
// 36, uppercase, concatenated) on 1000000
// random n in 1..=1000 from the LCG (seed
// 3602). Each case draws n, converts, and
// folds the answer into the checksum.
// Generation is inside the timed region.
// The checksum folds in each answer's
// length, then each character's byte
// value.
#include <stdio.h>

static const char TABLE[] =
    "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ";

/* Append x in `base` to out at *len. */
static void to_base(long long x, long long base,
                    char *out, int *len) {
    if (x == 0) {
        out[(*len)++] = '0';
        return;
    }
    char digits[16];
    int d = 0;
    while (x > 0) {
        digits[d++] = TABLE[x % base];
        x /= base;
    }
    while (d > 0)
        out[(*len)++] = digits[--d];
}

static int concat_hex36(long long n, char *out) {
    int len = 0;
    if (n <= 0) {
        out[len++] = '0';
        out[len++] = '0';
        return len;
    }
    to_base(n * n, 16, out, &len);
    to_base(n * n * n, 36, out, &len);
    return len;
}

static long long fold_check(long long check,
                            const char *got, int len) {
    check = (check * 131 + len) % 1000000007;
    for (int i = 0; i < len; i++)
        check = (check * 131 + (unsigned char)got[i])
            % 1000000007;
    return check;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3602;
    long long check = 0;
    char out[16];
    for (int c = 0; c < 1000000; c++) {
        long long n = next_random(&seed) % 1000 + 1;
        int len = concat_hex36(n, out);
        check = fold_check(check, out, len);
    }
    printf("1000000 random cases: checksum %lld\n",
           check);
    return 0;
}
