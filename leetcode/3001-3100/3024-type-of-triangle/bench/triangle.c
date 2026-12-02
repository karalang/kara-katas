// LeetCode #3024: Type of Triangle -- the bench twin of triangle.kara:
// the sides sorted, no triangle when the two shorter ones reach no
// further than the longest, then the kind read off the sorted sides.
// The kind comes back as a string copied to the heap, as Kāra's and
// Rust's `String` is, and the caller frees it.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static char *triangle_type(const int64_t *nums) {
    int64_t sides[3] = {nums[0], nums[1], nums[2]};
    qsort(sides, 3, sizeof(int64_t), cmp);
    if (sides[0] + sides[1] <= sides[2])
        return strdup("none");
    if (sides[0] == sides[2])
        return strdup("equilateral");
    else if (sides[0] == sides[1] || sides[1] == sides[2])
        return strdup("isosceles");
    else
        return strdup("scalene");
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const int64_t count = 200000, rounds = 10;
    const int64_t tops[3] = {3, 10, 100};
    int64_t seed = 3024;
    int64_t *cases = malloc(count * 3 * sizeof(int64_t));
    for (int64_t c = 0; c < count; c++) {
        int64_t top = tops[next_random(&seed) % 3];
        for (int i = 0; i < 3; i++)
            cases[c * 3 + i] = 1 + next_random(&seed) % top;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t c = 0; c < count; c++) {
            char *kind = triangle_type(cases + c * 3);
            check = (check * 31 + (int64_t)strlen(kind) + round) % 1000000007;
            free(kind);
        }
    printf("%lld triples, %lld rounds: checksum %lld\n", (long long)count, (long long)rounds, (long long)check);
    free(cases);
    return 0;
}
