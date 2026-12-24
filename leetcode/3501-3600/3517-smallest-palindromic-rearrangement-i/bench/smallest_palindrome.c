// LeetCode #3517 bench -- C: the star
// arm (counting sort over the 26 letters:
// half of each count in 'a'..'z' order,
// then the odd-count letter, then the half
// reversed) on 20 random palindromes of
// length 100000 (the constraint maximum)
// from the LCG (seed 3517): a left half of
// 50000 letters in a..z, mirrored. Each
// case counts 100000 letters, builds the
// 100000-letter answer and folds it into
// the checksum. Generation is inside the
// timed region. The checksum folds in each
// answer's length, then each letter as
// letter - 'a' + 1.
#include <stdio.h>
#include <string.h>

#define HALF 50000
#define N 100000

static unsigned char s[N];
static unsigned char half[HALF];
static unsigned char out[N];

static void smallest_palindrome(void) {
    long long counts[26] = {0};
    for (int i = 0; i < N; i++)
        counts[s[i] - 'a']++;
    int h = 0;
    int middle = -1;
    for (int c = 0; c < 26; c++) {
        for (long long i = 0; i < counts[c] / 2; i++)
            half[h++] = (unsigned char)('a' + c);
        if (counts[c] % 2 == 1)
            middle = 'a' + c;
    }
    int o = 0;
    for (int i = 0; i < h; i++)
        out[o++] = half[i];
    if (middle >= 0)
        out[o++] = (unsigned char)middle;
    for (int i = h - 1; i >= 0; i--)
        out[o++] = half[i];
}

static long long fold_check(long long check) {
    check = (check * 131 + N) % 1000000007;
    for (int i = 0; i < N; i++)
        check = (check * 131 + (out[i] - 'a' + 1)) % 1000000007;
    return check;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3517;
    long long check = 0;
    for (int c = 0; c < 20; c++) {
        for (int i = 0; i < HALF; i++)
            s[i] = (unsigned char)('a' + next_random(&seed) % 26);
        for (int i = 0; i < HALF; i++)
            s[HALF + i] = s[HALF - 1 - i];
        smallest_palindrome();
        check = fold_check(check);
    }
    printf("20 random cases: checksum %lld\n", check);
    return 0;
}
