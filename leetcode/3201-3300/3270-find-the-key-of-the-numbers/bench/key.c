// LeetCode #3270 -- the bench, in C, the same as key.kara: for each of
// the four places, the smallest of the three numbers' digits there.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define COUNT 2000000

static int64_t min64(int64_t a, int64_t b) { return a < b ? a : b; }

static int64_t generate_key(int64_t num1, int64_t num2, int64_t num3) {
    int64_t key = 0, place = 1;
    for (int i = 0; i < 4; i++) {
        int64_t digit = min64(min64(num1 / place % 10, num2 / place % 10), num3 / place % 10);
        key += digit * place;
        place *= 10;
    }
    return key;
}

static int64_t seed = 3270;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    // 2000000 random triples from 1 to 9999, the constraints' range, all
    // drawn before any is answered
    int64_t *triples = malloc(sizeof(int64_t) * 3 * COUNT);
    for (int64_t i = 0; i < COUNT; i++) {
        int64_t a = 1 + next_random() % 9999;
        int64_t b = 1 + next_random() % 9999;
        int64_t c = 1 + next_random() % 9999;
        triples[3 * i] = a;
        triples[3 * i + 1] = b;
        triples[3 * i + 2] = c;
    }
    int64_t total = 0, check = 0;
    for (int64_t i = 0; i < COUNT; i++) {
        int64_t key = generate_key(triples[3 * i], triples[3 * i + 1], triples[3 * i + 2]);
        total += key;
        check = (check * 31 + key) % 1000000007;
    }
    free(triples);
    printf("2000000 random triples: key sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
