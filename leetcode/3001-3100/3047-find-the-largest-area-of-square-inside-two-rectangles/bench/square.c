// LeetCode #3047 -- the bench twin of square.kara in C.
#include <stdint.h>
#include <stdio.h>

#define COUNT 10
#define SIZE 1000
#define ROUNDS 3

static int64_t min64(int64_t a, int64_t b) { return a < b ? a : b; }
static int64_t max64(int64_t a, int64_t b) { return a > b ? a : b; }

static int64_t bl[COUNT][SIZE][2], tr[COUNT][SIZE][2];

static int64_t largest_square_area(int64_t (*bottom_left)[2], int64_t (*top_right)[2], int n) {
    int64_t side = 0;
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++) {
            int64_t width = min64(top_right[i][0], top_right[j][0]) - max64(bottom_left[i][0], bottom_left[j][0]);
            int64_t height = min64(top_right[i][1], top_right[j][1]) - max64(bottom_left[i][1], bottom_left[j][1]);
            side = max64(side, min64(width, height));
        }
    return side * side;
}

static int64_t seed = 3047;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    for (int c = 0; c < COUNT; c++)
        for (int i = 0; i < SIZE; i++) {
            int64_t a = 1 + next_random() % 5000;
            int64_t b = 1 + next_random() % 5000;
            int64_t cc = a + 1 + next_random() % 5000;
            int64_t d = b + 1 + next_random() % 5000;
            bl[c][i][0] = a;
            bl[c][i][1] = b;
            tr[c][i][0] = cc;
            tr[c][i][1] = d;
        }
    int64_t check = 0;
    for (int round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + largest_square_area(bl[c], tr[c], SIZE) % 1000000007 + round) % 1000000007;
    printf("%d sets of %d rectangles, %d rounds: checksum %lld\n", COUNT, SIZE, ROUNDS, (long long)check);
    return 0;
}
