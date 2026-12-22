// LeetCode #1836 bench -- C: the star arm's counting pass on 200
// rounds of 100000 numbers from 0 to 10000, drawn from the LCG.
// The counts live in an array over the bounded value range, cleared
// per round; the other mirrors use a hash map. The sink folds each
// round's kept length + kept sum.
#include <stdio.h>
#include <string.h>

static int counts[10001];
static int arr[100000];

int main(void) {
    long long seed = 1836;
    long long check = 0;
    for (int round = 0; round < 200; round++) {
        memset(counts, 0, sizeof counts);
        for (int i = 0; i < 100000; i++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            arr[i] = (int)((seed / 65536) % 10001);
            counts[arr[i]]++;
        }
        long long kept = 0;
        long long sum = 0;
        for (int i = 0; i < 100000; i++) {
            if (counts[arr[i]] == 1) {
                kept++;
                sum += arr[i];
            }
        }
        check = (check * 131 + kept + sum) % 1000000007;
    }
    printf("200 rounds of 100000 numbers: checksum %lld\n", check);
    return 0;
}
