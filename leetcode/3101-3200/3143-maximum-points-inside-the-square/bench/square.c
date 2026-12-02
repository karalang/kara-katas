// LeetCode #3143 -- the ★ arm in C: each letter's nearest radius
// max(|x|, |y|) kept, the least second radius is the limit, and the
// answer is the points strictly inside it.
#include <stdint.h>
#include <stdio.h>

#define N 100000

static int64_t iabs(int64_t v) { return v < 0 ? -v : v; }
static int64_t radius_of(const int64_t *p) {
    int64_t a = iabs(p[0]), b = iabs(p[1]);
    return a > b ? a : b;
}

static int64_t max_points_inside_square(int64_t points[][2], const char *s, int n) {
    int64_t none = INT64_MAX;
    int64_t nearest[26];
    for (int t = 0; t < 26; t++) nearest[t] = none;
    int64_t limit = none;
    for (int i = 0; i < n; i++) {
        int64_t radius = radius_of(points[i]);
        int tag = s[i] - 'a';
        if (radius < nearest[tag]) {
            if (nearest[tag] < limit) limit = nearest[tag];
            nearest[tag] = radius;
        } else if (radius < limit) {
            limit = radius;
        }
    }
    int64_t count = 0;
    for (int i = 0; i < n; i++)
        if (radius_of(points[i]) < limit) count++;
    return count;
}

static int64_t seed = 3143;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t coordinate(int64_t limit) {
    int64_t a = next_random();
    int64_t b = next_random();
    return (a * 32768 + b) % (2 * limit + 1) - limit;
}

int main(void) {
    static int64_t points[8][N][2];
    static char tags[8][N];
    for (int c = 0; c < 8; c++) {
        for (int i = 0; i < N; i++) {
            points[c][i][0] = coordinate(1000000000);
            points[c][i][1] = coordinate(1000000000);
            tags[c][i] = (char)('a' + next_random() % 26);
        }
    }
    int64_t check = 0;
    for (int r = 0; r < 8; r++)
        for (int c = 0; c < 8; c++)
            check = (check * 31 + max_points_inside_square(points[c], tags[c], N)) % 1000000007;
    printf("8 cases of 100000 points, 8 rounds: checksum %lld\n", (long long)check);
    return 0;
}
