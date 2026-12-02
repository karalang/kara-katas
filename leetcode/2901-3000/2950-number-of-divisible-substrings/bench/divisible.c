// LeetCode #2950: Number of Divisible Substrings -- C mirror of
// divisible.kara (★): every start, the substring grown one letter at a
// time with its mapped sum kept as it goes.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t mapped(char c) {
    static const int64_t groups[9] = {2, 3, 3, 3, 3, 3, 3, 3, 3};
    int64_t at = c - 'a', digit = 1;
    while (at >= groups[digit - 1]) { at -= groups[digit - 1]; digit++; }
    return digit;
}

static int64_t count_divisible_substrings(const char *word, int64_t n) {
    int64_t *values = malloc(sizeof(int64_t) * n);
    for (int64_t i = 0; i < n; i++) values[i] = mapped(word[i]);
    int64_t count = 0;
    for (int64_t start = 0; start < n; start++) {
        int64_t sum = 0;
        for (int64_t end = start; end < n; end++) {
            sum += values[end];
            if (sum % (end - start + 1) == 0) count++;
        }
    }
    free(values);
    return count;
}

static int64_t seed = 2950;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int64_t count = 20, rounds = 2, n = 2000;
    char *words = malloc(n * count);
    for (int64_t k = 0; k < n * count; k++) words[k] = 'a' + next_random() % 26;
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t c = 0; c < count; c++)
            check = (check * 31 + count_divisible_substrings(words + c * n, n) + round) % 1000000007;
    printf("%lld words of 2000 letters, %lld rounds: checksum %lld\n", (long long)count, (long long)rounds, (long long)check);
    free(words);
    return 0;
}
