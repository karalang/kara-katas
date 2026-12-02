// LeetCode #3046 -- the bench twin of split.kara in C, the counts in an
// open addressing table cleared for every array.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define COUNT 20000
#define SIZE 100
#define ROUNDS 10
#define TABLE 256

static int64_t keys[TABLE];
static int64_t counts[TABLE];

static int is_possible_to_split(const int64_t *nums) {
    memset(keys, 0, sizeof keys);
    memset(counts, 0, sizeof counts);
    for (int i = 0; i < SIZE; i++) {
        uint64_t at = ((uint64_t)nums[i] * 0x9E3779B97F4A7C15ull) >> 56;
        while (keys[at] != 0 && keys[at] != nums[i]) at = (at + 1) & (TABLE - 1);
        keys[at] = nums[i];
        counts[at]++;
    }
    for (int k = 0; k < TABLE; k++)
        if (counts[k] > 2) return 0;
    return 1;
}

static int64_t seed = 3046;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    int64_t *cases = malloc(sizeof(int64_t) * COUNT * SIZE);
    for (int i = 0; i < COUNT * SIZE; i++) cases[i] = 1 + next_random() % 100;
    int64_t check = 0;
    for (int round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++) {
            int64_t split = is_possible_to_split(cases + c * SIZE) ? 2 : 1;
            check = (check * 31 + split + round) % 1000000007;
        }
    printf("%d arrays of %d numbers, %d rounds: checksum %lld\n", COUNT, SIZE, ROUNDS, (long long)check);
    free(cases);
    return 0;
}
