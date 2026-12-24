// LeetCode #3492 bench -- C: the star arm (the
// closed form min(n * n, max_weight / w)) on
// 5,000,000 random queries (n in 1..=1000, w in
// 1..=1000, max_weight = 1 + 30517 * r for a draw r
// in 0..32767, so up to 999950540) from the LCG
// (seed 3492). Generation is inside the timed
// region. The checksum folds in each answer.
#include <stdio.h>

static long long max_containers(long long n, long long w,
                                long long max_weight) {
    long long deck = n * n;
    long long by_weight = max_weight / w;
    return deck < by_weight ? deck : by_weight;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3492;
    long long check = 0;
    for (int c = 0; c < 5000000; c++) {
        long long n = 1 + next_random(&seed) % 1000;
        long long w = 1 + next_random(&seed) % 1000;
        long long max_weight = 1 + next_random(&seed) * 30517;
        check = (check * 131 + max_containers(n, w, max_weight))
            % 1000000007;
    }
    printf("5000000 random cases: checksum %lld\n", check);
    return 0;
}
