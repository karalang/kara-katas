// LeetCode #3488 bench -- C: the star arm (group the
// indices of each value, binary-search the queried index
// inside its group, take the nearer group neighbour on
// the circle) on 50 random instances of n = 10000 values
// in 1..1000 with 10000 queries, from the LCG (seed
// 3488). Generation is inside the timed region. The
// groups live in one flat array laid out by a counting
// pass over the bounded value range, where the other
// mirrors use a map of vectors. The checksum folds in
// each answer element.
#include <stdio.h>
#include <string.h>

#define N 10000
#define VMAX 1000

static long long nums[N];
static long long queries[N];
static long long positions[N];
static long long start[VMAX + 2];
static long long cursor[VMAX + 2];

static void solve(long long *check) {
    memset(start, 0, sizeof start);
    for (int i = 0; i < N; i++) start[nums[i] + 1]++;
    for (int v = 1; v <= VMAX + 1; v++) start[v] += start[v - 1];
    memcpy(cursor, start, sizeof cursor);
    for (int i = 0; i < N; i++) positions[cursor[nums[i]]++] = i;
    for (int qi = 0; qi < N; qi++) {
        long long q = queries[qi];
        long long lo = start[nums[q]];
        long long hi = start[nums[q] + 1];
        long long here;
        if (hi - lo == 1) {
            here = -1;
        } else {
            long long a = lo, b = hi;
            while (a < b) {
                long long mid = a + (b - a) / 2;
                if (positions[mid] < q) a = mid + 1;
                else b = mid;
            }
            long long prev = positions[a == lo ? hi - 1 : a - 1];
            long long next = positions[a + 1 == hi ? lo : a + 1];
            long long left = (q - prev + N) % N;
            long long right = (next - q + N) % N;
            here = left < right ? left : right;
        }
        *check = (*check * 131 + here) % 1000000007;
    }
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3488;
    long long check = 0;
    for (int c = 0; c < 50; c++) {
        for (int i = 0; i < N; i++) nums[i] = 1 + next_random(&seed) % 1000;
        for (int i = 0; i < N; i++) queries[i] = next_random(&seed) % 10000;
        solve(&check);
    }
    printf("50 random cases: checksum %lld\n", check);
    return 0;
}
