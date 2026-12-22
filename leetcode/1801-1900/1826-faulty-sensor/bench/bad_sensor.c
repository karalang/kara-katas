// LeetCode #1826 bench -- C: the star arm (first difference, both
// hypotheses) on 200 rounds of 100000 values from 0 to 100, drawn
// from the LCG, the dropped value at position 99990 and the faulty
// sensor alternating each round.
#include <stdio.h>

static int truth[100001];
static int sensor1[100000];
static int sensor2[100000];

static int bad_sensor(const int *s1, const int *s2, int n) {
    int i = 0;
    while (i < n && s1[i] == s2[i]) i++;
    if (i == n) return -1;
    int hyp1 = 1, hyp2 = 1;
    for (int k = i; k < n - 1; k++) {
        if (s1[k] != s2[k + 1]) { hyp1 = 0; break; }
    }
    for (int k = i; k < n - 1; k++) {
        if (s2[k] != s1[k + 1]) { hyp2 = 0; break; }
    }
    if (hyp1 && !hyp2) return 1;
    if (hyp2 && !hyp1) return 2;
    return -1;
}

int main(void) {
    long long seed = 1826;
    long long check = 0;
    for (int round = 0; round < 200; round++) {
        for (int i = 0; i < 100001; i++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            truth[i] = (int)((seed / 65536) % 101);
        }
        int *faulty_arr = (round % 2 == 0) ? sensor1 : sensor2;
        int *other = (round % 2 == 0) ? sensor2 : sensor1;
        for (int k = 0; k < 100000; k++) {
            faulty_arr[k] = (k < 99990) ? truth[k] : truth[k + 1];
            other[k] = truth[k];
        }
        check = (check * 131 + bad_sensor(sensor1, sensor2, 100000) + 2) % 1000000007;
    }
    printf("200 rounds of 100000 numbers: checksum %lld\n", check);
    return 0;
}
