// Mirror of height.kara (the ★ arm) and its bench.
#include <stdint.h>
#include <stdio.h>

static int64_t build(int64_t first, int64_t second) {
    int64_t have[2] = {first, second};
    int64_t row = 1;
    while (have[(row - 1) % 2] >= row) {
        have[(row - 1) % 2] -= row;
        row += 1;
    }
    return row - 1;
}

static int64_t max_height_of_triangle(int64_t red, int64_t blue) {
    int64_t a = build(red, blue), b = build(blue, red);
    return a > b ? a : b;
}

int main(void) {
    int64_t total = 0, check = 0;
    for (int round = 0; round < 2; round++) {
        for (int64_t red = 1; red <= 650; red++) {
            for (int64_t blue = 1; blue <= 650; blue++) {
                int64_t h = max_height_of_triangle(red, blue);
                total += h;
                check = (check * 31 + h) % 1000000007;
            }
        }
    }
    printf("every pair of 1 to 650 balls, 2 rounds: height sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
