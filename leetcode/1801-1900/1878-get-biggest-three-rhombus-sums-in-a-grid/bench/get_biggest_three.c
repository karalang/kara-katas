// LeetCode #1878: Get Biggest Three Rhombus Sums in a Grid -- the bench in
// C: the same ★ algorithm and workload as get_biggest_three.kara, the three
// biggest kept in a sorted array of at most three.
#include <stdint.h>
#include <stdio.h>

static int64_t seed = 1878;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static void keep(int64_t *top, int *len, int64_t sum) {
    for (int i = 0; i < *len; i++)
        if (top[i] == sum) return;
    int i = *len < 3 ? (*len)++ : 3;
    while (i > 0 && top[i - 1] < sum) {
        if (i < 3) top[i] = top[i - 1];
        i--;
    }
    if (i < 3) top[i] = sum;
}

static int get_biggest_three(int64_t grid[50][50], int m, int n, int64_t *top) {
    int len = 0;
    for (int r = 0; r < m; r++)
        for (int c = 0; c < n; c++) {
            keep(top, &len, grid[r][c]);
            for (int k = 1; r + 2 * k < m && c >= k && c + k < n; k++) {
                int64_t sum = 0;
                for (int i = 0; i < k; i++) {
                    sum += grid[r + i][c + i];
                    sum += grid[r + k + i][c + k - i];
                    sum += grid[r + 2 * k - i][c - i];
                    sum += grid[r + k - i][c - k + i];
                }
                keep(top, &len, sum);
            }
        }
    return len;
}

int main(void) {
    static int64_t grids[100][50][50];
    for (int g = 0; g < 100; g++)
        for (int r = 0; r < 50; r++)
            for (int c = 0; c < 50; c++) grids[g][r][c] = 1 + next_random() % 100000;
    int64_t check = 0;
    for (int64_t call = 0; call < 500; call++) {
        int64_t top[3];
        int len = get_biggest_three(grids[(check * 7 + call) % 100], 50, 50, top);
        for (int i = 0; i < len; i++) check = (check * 31 + top[i]) % 1000000007;
    }
    printf("500 calls: checksum %lld\n", (long long)check);
    return 0;
}
