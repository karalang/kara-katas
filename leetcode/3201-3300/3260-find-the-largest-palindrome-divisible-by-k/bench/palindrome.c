// LeetCode #3260 -- a greedy over the digit pairs, outermost first, with
// a table that says which remainders the pairs further in can still
// make. Pair i is the digit at i and its mirror at n - 1 - i, worth
// (10^i + 10^(n-1-i)) mod k for each unit of the digit, or just 10^i
// for the middle digit of an odd length. reach[i][r]: the pairs i and
// further in can sum to r mod k. Each pair takes the largest digit that
// leaves the rest a reachable remainder. O(n k)

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static char *largest_palindrome(int64_t n, int64_t k) {
    int64_t pairs = (n + 1) / 2;
    // power[i] = 10^i mod k
    int64_t *power = malloc(sizeof(int64_t) * n);
    power[0] = 1 % k;
    for (int64_t i = 1; i < n; i++) power[i] = power[i - 1] * 10 % k;
    int64_t *weight = malloc(sizeof(int64_t) * pairs);
    for (int64_t i = 0; i < pairs; i++)
        weight[i] = i == n - 1 - i ? power[i] : (power[i] + power[n - 1 - i]) % k;
    char **reach = malloc(sizeof(char *) * (pairs + 1));
    for (int64_t i = 0; i <= pairs; i++) reach[i] = calloc(k, 1);
    reach[pairs][0] = 1;
    for (int64_t i = pairs - 1; i >= 0; i--)
        for (int64_t r = 0; r < k; r++)
            if (reach[i + 1][r])
                for (int64_t d = 0; d < 10; d++) reach[i][(r + d * weight[i]) % k] = 1;
    int64_t *digits = calloc(n, sizeof(int64_t));
    // the remainder the pairs from i on still have to make
    int64_t need = 0;
    for (int64_t i = 0; i < pairs; i++) {
        int64_t d = 9;
        while (!reach[i + 1][((need - d * weight[i]) % k + k) % k]) d--;
        digits[i] = d;
        digits[n - 1 - i] = d;
        need = ((need - d * weight[i]) % k + k) % k;
    }
    // one small string per digit, then joined, as the other languages do
    char **parts = malloc(sizeof(char *) * n);
    for (int64_t i = 0; i < n; i++) {
        parts[i] = malloc(2);
        parts[i][0] = (char)('0' + digits[i]);
        parts[i][1] = 0;
    }
    char *s = malloc(n + 1);
    for (int64_t i = 0; i < n; i++) {
        s[i] = parts[i][0];
        free(parts[i]);
    }
    s[n] = 0;
    free(parts);
    free(digits);
    for (int64_t i = 0; i <= pairs; i++) free(reach[i]);
    free(reach);
    free(weight);
    free(power);
    return s;
}

static int64_t fold(const char *s) {
    // a hash of a long answer: its digits folded left to right
    int64_t h = 0;
    for (; *s; s++) h = (h * 131 + (*s - '0') + 1) % 1000000007;
    return h;
}

int main(void) {
    // every k from 1 to 9 at 100000 digits, the constraints' most, and
    // the three lengths below it
    int64_t lengths[4] = {100000, 99999, 99998, 99997};
    int64_t check = 0, nines = 0;
    for (int l = 0; l < 4; l++)
        for (int64_t k = 1; k < 10; k++) {
            char *s = largest_palindrome(lengths[l], k);
            for (char *p = s; *p; p++) nines += *p == '9';
            check = (check * 31 + fold(s)) % 1000000007;
            free(s);
        }
    printf("9 divisors at 4 lengths: %lld nines, checksum %lld\n", (long long)nines, (long long)check);
    return 0;
}
