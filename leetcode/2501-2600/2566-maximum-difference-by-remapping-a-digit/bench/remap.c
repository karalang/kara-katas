// LeetCode #2566 bench, C: the ★ arm (the first digit that is not 9
// raised to 9, the first digit lowered to 0, both read off the decimal
// text) over 300000 numbers, 10 passes.
#include <stdint.h>
#include <stdio.h>

#define NUMS 300000

static int64_t seed = 2566;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide_random(void) {
    int64_t hi = next_random();
    return hi * 32768 + next_random();
}

static int64_t remapped(const char *text, char from, char to) {
    int64_t value = 0;
    for (const char *c = text; *c; c++) value = value * 10 + ((*c == from ? to : *c) - '0');
    return value;
}

static int64_t min_max_difference(int64_t num) {
    char text[24];
    snprintf(text, sizeof text, "%lld", (long long)num);
    int64_t high = num;
    for (const char *c = text; *c; c++)
        if (*c != '9') {
            high = remapped(text, *c, '9');
            break;
        }
    return high - remapped(text, text[0], '0');
}

int main(void) {
    static int64_t nums[NUMS];
    for (int i = 0; i < NUMS; i++) nums[i] = wide_random() % 100000000 + 1;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        for (int k = 0; k < 3000; k++) {
            int64_t at = wide_random() % NUMS;
            nums[at] = wide_random() % 100000000 + 1;
        }
        int64_t start = check % NUMS;
        for (int64_t i = 0; i < NUMS; i++) {
            int64_t v = min_max_difference(nums[(start + i) % NUMS]);
            check = (check * 31 + v + pass) % 1000000007;
        }
    }
    printf("10 passes over 300000 numbers: checksum %lld\n", (long long)check);
    return 0;
}
