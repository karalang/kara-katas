/* LeetCode #2330 bench -- C: the star arm (two pointers over
   the bytes, counting mismatched mirror pairs, stopping at the
   third) on 100000 random cases from the LCG: length 1..48 over
   `abcd`. */
#include <stdio.h>

static int make_palindrome(const char *s, long long n) {
    int bad = 0;
    long long i = 0, j = n - 1;
    while (i < j) {
        if (s[i] != s[j]) {
            if (++bad > 2) return 0;
        }
        i++;
        j--;
    }
    return 1;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    const char *letters = "abcd";
    long long seed = 2330;
    long long check = 0;
    for (int c = 0; c < 100000; c++) {
        long long n = 1 + next_random(&seed) % 48;
        char s[64];
        for (long long i = 0; i < n; i++) {
            s[i] = letters[next_random(&seed) % 4];
        }
        long long got = make_palindrome(s, n);
        check = (check * 131 + got) % 1000000007;
    }
    printf("100000 random cases: checksum %lld\n", check);
    return 0;
}
