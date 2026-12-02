// LeetCode #2974: Minimum Number Game -- the bench twin of game.kara: the
// numbers sorted with each pair swapped.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define COUNT 100000
#define N 100
#define ROUNDS 10

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static void number_game(const int64_t *nums, int n, int64_t *arr) {
    memcpy(arr, nums, n * sizeof(int64_t));
    qsort(arr, n, sizeof(int64_t), cmp);
    for (int i = 0; i < n; i += 2) {
        int64_t t = arr[i];
        arr[i] = arr[i + 1];
        arr[i + 1] = t;
    }
}

static int64_t seed = 2974;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t cases[COUNT][N];

int main(void) {
    for (int c = 0; c < COUNT; c++)
        for (int i = 0; i < N; i++) cases[c][i] = 1 + next_random() % 100;
    int64_t check = 0;
    int64_t arr[N];
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++) {
            number_game(cases[c], N, arr);
            check = (check * 31 + arr[0] * 101 + arr[N - 1] + round) % 1000000007;
        }
    printf("%d lists of %d numbers, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    return 0;
}
