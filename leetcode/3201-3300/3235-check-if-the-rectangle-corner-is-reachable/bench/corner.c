// LeetCode #3235 -- the corners are cut off from each other exactly
// when a chain of touching circles joins the left or top side to the
// right or bottom side, or a circle covers a corner. Union-find over
// the circles with two extra nodes for the two pairs of sides; two
// circles join when they meet at a point inside the rectangle, tested
// at the point on the segment between their centres weighted by the
// radii. O(n^2 a(n))

#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static bool covers(int64_t x, int64_t y, int64_t r, int64_t px, int64_t py) {
    return (x - px) * (x - px) + (y - py) * (y - py) <= r * r;
}

static int64_t find(int64_t *parent, int64_t a) {
    while (parent[a] != a) {
        parent[a] = parent[parent[a]];
        a = parent[a];
    }
    return a;
}

static void join(int64_t *parent, int64_t a, int64_t b) {
    int64_t ra = find(parent, a);
    int64_t rb = find(parent, b);
    parent[ra] = rb;
}

static int64_t absolute(int64_t v) { return v < 0 ? -v : v; }

static bool can_reach_corner(int64_t x_corner, int64_t y_corner, int64_t (*circles)[3], int64_t n) {
    /* n stands for the left and top sides, n + 1 for the right and bottom */
    int64_t *parent = malloc(sizeof(int64_t) * (n + 2));
    for (int64_t i = 0; i < n + 2; i++) {
        parent[i] = i;
    }
    bool result = true;
    for (int64_t i = 0; i < n && result; i++) {
        int64_t x = circles[i][0], y = circles[i][1], r = circles[i][2];
        if (covers(x, y, r, 0, 0) || covers(x, y, r, x_corner, y_corner)) {
            result = false;
            break;
        }
        if ((x <= x_corner && absolute(y - y_corner) <= r) || (y <= y_corner && x <= r) || (y > y_corner && covers(x, y, r, 0, y_corner))) {
            join(parent, i, n);
        }
        if ((y <= y_corner && absolute(x - x_corner) <= r) || (x <= x_corner && y <= r) || (x > x_corner && covers(x, y, r, x_corner, 0))) {
            join(parent, i, n + 1);
        }
        for (int64_t j = 0; j < i; j++) {
            int64_t a = circles[j][0], b = circles[j][1], s = circles[j][2];
            bool meet = (x - a) * (x - a) + (y - b) * (y - b) <= (r + s) * (r + s);
            if (meet && x * s + a * r < (r + s) * x_corner && y * s + b * r < (r + s) * y_corner) {
                join(parent, i, j);
            }
        }
    }
    if (result) {
        result = find(parent, n) != find(parent, n + 1);
    }
    free(parent);
    return result;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static int64_t wide(int64_t *seed) {
    int64_t high = next_random(seed);
    return high * 32768 + next_random(seed);
}

int main(void) {
    /* 40 rectangles of 5 * 10^8 to 10^9 a side, each holding 1000
       circles, the constraints' most, of radius up to a 40th of the
       shorter side; a circle over a corner is drawn again. All are drawn
       before any is answered */
    int64_t seed = 3235;
    int64_t corners[40][2];
    static int64_t circles[40][1000][3];
    for (int t = 0; t < 40; t++) {
        int64_t x_corner = 500000000 + wide(&seed) % 500000001;
        int64_t y_corner = 500000000 + wide(&seed) % 500000001;
        corners[t][0] = x_corner;
        corners[t][1] = y_corner;
        int64_t shorter = x_corner < y_corner ? x_corner : y_corner;
        int count = 0;
        while (count < 1000) {
            int64_t x = 1 + wide(&seed) % x_corner;
            int64_t y = 1 + wide(&seed) % y_corner;
            int64_t r = 1 + wide(&seed) % (shorter / 40);
            if (!covers(x, y, r, 0, 0) && !covers(x, y, r, x_corner, y_corner)) {
                circles[t][count][0] = x;
                circles[t][count][1] = y;
                circles[t][count][2] = r;
                count++;
            }
        }
    }
    int reachable = 0;
    int64_t check = 0;
    for (int t = 0; t < 40; t++) {
        bool found = can_reach_corner(corners[t][0], corners[t][1], circles[t], 1000);
        if (found) {
            reachable++;
        }
        check = (check * 31 + (found ? corners[t][0] % 1000003 : corners[t][1] % 1000003)) % 1000000007;
    }
    printf("40 rectangles of 1000 circles: reachable %d, checksum %lld\n", reachable, (long long)check);
    return 0;
}
