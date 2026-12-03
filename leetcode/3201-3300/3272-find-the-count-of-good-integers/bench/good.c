// LeetCode #3272 -- the bench, in C, the same as good.kara: every
// palindrome of n digits from its first half as text, those k divides
// gathered by their sorted digits in an open-addressing set of strings,
// each multiset counting its arrangements with no leading zero.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char **keys;
    int64_t capacity, size;
} Set;

static uint64_t hash_text(const char *s) {
    uint64_t h = 1469598103934665603ULL;
    for (; *s; s++) h = (h ^ (unsigned char)*s) * 1099511628211ULL;
    return h;
}

static int64_t slot(const Set *t, const char *key) {
    int64_t i = (int64_t)(hash_text(key) & (uint64_t)(t->capacity - 1));
    while (t->keys[i] && strcmp(t->keys[i], key) != 0) i = (i + 1) & (t->capacity - 1);
    return i;
}

static void set_insert(Set *t, const char *key) {
    if ((t->size + 1) * 2 > t->capacity) {
        Set bigger = {calloc(t->capacity * 2, sizeof(char *)), t->capacity * 2, 0};
        for (int64_t i = 0; i < t->capacity; i++)
            if (t->keys[i]) {
                bigger.keys[slot(&bigger, t->keys[i])] = t->keys[i];
                bigger.size++;
            }
        free(t->keys);
        *t = bigger;
    }
    int64_t s = slot(t, key);
    if (!t->keys[s]) {
        t->keys[s] = strdup(key);
        t->size++;
    }
}

static int compare_char(const void *a, const void *b) {
    return *(const char *)a - *(const char *)b;
}

static int64_t factorial(int64_t n) {
    int64_t result = 1;
    for (int64_t i = 1; i <= n; i++) result *= i;
    return result;
}

static int64_t count_good_integers(int64_t n, int64_t k) {
    int64_t half = (n + 1) / 2, low = 1;
    for (int64_t i = 1; i < half; i++) low *= 10;
    Set seen = {calloc(8, sizeof(char *)), 8, 0};
    char text[32], palindrome[32];
    for (int64_t first = low; first < low * 10; first++) {
        int len = snprintf(text, sizeof text, "%lld", (long long)first);
        memcpy(palindrome, text, len);
        int at = len;
        for (int i = len - 1 - (int)(n % 2); i >= 0; i--) palindrome[at++] = text[i];
        palindrome[at] = 0;
        if (strtoll(palindrome, NULL, 10) % k == 0) {
            qsort(palindrome, at, 1, compare_char);
            set_insert(&seen, palindrome);
        }
    }
    int64_t total = 0;
    for (int64_t i = 0; i < seen.capacity; i++) {
        if (!seen.keys[i]) continue;
        int64_t counts[10] = {0};
        for (const char *c = seen.keys[i]; *c; c++) counts[*c - '0']++;
        int64_t arrangements = factorial(n);
        for (int d = 0; d < 10; d++) arrangements /= factorial(counts[d]);
        if (counts[0] > 0) {
            int64_t leading = factorial(n - 1) / factorial(counts[0] - 1);
            for (int d = 1; d < 10; d++) leading /= factorial(counts[d]);
            arrangements -= leading;
        }
        total += arrangements;
        free(seen.keys[i]);
    }
    free(seen.keys);
    return total;
}

int main(void) {
    // every n from 1 to 10 and k from 1 to 9, the constraints' whole
    // range, 3 rounds
    int64_t total = 0, check = 0;
    for (int round = 0; round < 3; round++)
        for (int64_t n = 1; n <= 10; n++)
            for (int64_t k = 1; k <= 9; k++) {
                int64_t count = count_good_integers(n, k);
                total += count;
                check = (check * 31 + count) % 1000000007;
            }
    printf("90 cases, 3 rounds: count sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
