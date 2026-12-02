// LeetCode #3043 -- the bench twin of prefix.kara in C, the set an open
// addressing table of the prefixes, cleared for every case.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define TABLE (1 << 20)

static int64_t table[TABLE];

static uint64_t slot_of(int64_t key) {
    uint64_t h = (uint64_t)key * 0x9E3779B97F4A7C15ull;
    return h >> 44;
}

static void insert(int64_t key) {
    uint64_t at = slot_of(key);
    while (table[at] != 0 && table[at] != key) at = (at + 1) & (TABLE - 1);
    table[at] = key;
}

static int contains(int64_t key) {
    uint64_t at = slot_of(key);
    while (table[at] != 0) {
        if (table[at] == key) return 1;
        at = (at + 1) & (TABLE - 1);
    }
    return 0;
}

static int64_t digit_count(int64_t x) {
    int64_t count = 0;
    while (x > 0) {
        x /= 10;
        count++;
    }
    return count;
}

static int64_t longest_common_prefix(const int64_t *arr1, const int64_t *arr2, int n) {
    memset(table, 0, sizeof table);
    for (int i = 0; i < n; i++)
        for (int64_t p = arr1[i]; p > 0; p /= 10) insert(p);
    int64_t best = 0;
    for (int i = 0; i < n; i++) {
        int64_t p = arr2[i];
        while (p > 0 && !contains(p)) p /= 10;
        int64_t c = digit_count(p);
        if (c > best) best = c;
    }
    return best;
}

static int64_t seed = 3043;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static void random_list(int64_t *list, int size) {
    for (int i = 0; i < size; i++) {
        int64_t len = 5 + next_random() % 4;
        int64_t x = 0;
        for (int64_t k = 0; k < len; k++) x = x * 10 + 1 + next_random() % 9;
        list[i] = x;
    }
}

int main(void) {
    enum { COUNT = 10, SIZE = 50000, ROUNDS = 5 };
    int64_t *arr1 = malloc(sizeof(int64_t) * COUNT * SIZE);
    int64_t *arr2 = malloc(sizeof(int64_t) * COUNT * SIZE);
    for (int c = 0; c < COUNT; c++) {
        random_list(arr1 + c * SIZE, SIZE);
        random_list(arr2 + c * SIZE, SIZE);
    }
    int64_t check = 0;
    for (int round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + longest_common_prefix(arr1 + c * SIZE, arr2 + c * SIZE, SIZE) + round) % 1000000007;
    printf("%d cases of %d numbers a side, %d rounds: checksum %lld\n", COUNT, SIZE, ROUNDS, (long long)check);
    free(arr1);
    free(arr2);
    return 0;
}
