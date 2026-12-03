// LeetCode #2697: Lexicographically Smallest Palindrome -- the ★ arm in C,
// benched: two indices walk in from the ends and each mirrored pair
// becomes the smaller letter, the same workload as palindrome.kara. The
// string is copied into a new buffer, as the Kāra arm's answer is a new
// string.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static char *make_smallest_palindrome(const char *s, int64_t n) {
    char *letters = malloc(n + 1);
    memcpy(letters, s, n + 1);
    int64_t i = 0, j = n - 1;
    while (i < j) {
        char m = letters[i] < letters[j] ? letters[i] : letters[j];
        letters[i] = m;
        letters[j] = m;
        i++;
        j--;
    }
    return letters;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static int64_t place(int64_t *seed, int64_t n) {
    int64_t a = next_random(seed);
    int64_t b = next_random(seed);
    return (a * 32768 + b) % n;
}

int main(void) {
    int64_t n = 100000, seed = 2697;
    const char *alphabet = "abcdefghijklmnopqrstuvwxyz";
    char *letters = malloc(n + 1);
    for (int64_t i = 0; i < n; i++) letters[i] = alphabet[place(&seed, 26)];
    letters[n] = 0;
    int64_t check = 0;
    for (int64_t p = 0; p < 1000; p++) {
        for (int k = 0; k < 1000; k++) {
            int64_t at = place(&seed, n);
            letters[at] = alphabet[place(&seed, 26)];
        }
        char *answer = make_smallest_palindrome(letters, n);
        for (int k = 0; k < 100; k++) check = (check * 31 + (unsigned char)answer[place(&seed, n)]) % 1000000007;
        check = (check + p) % 1000000007;
        free(answer);
    }
    printf("1000 passes over %lld letters: checksum %lld\n", (long long)n, (long long)check);
    free(letters);
    return 0;
}
