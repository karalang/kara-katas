/* LeetCode #2307 bench -- C: the star arm (weighted union-find;
   variable ids by linear search over the names seen so far, since
   a case has at most 9 variables, weight[x] = x / parent[x], path
   compression in find) on 20000 random cases from the LCG: 2..9
   variables, 0..15 equations, values from powers of two. */
#include <stdio.h>
#include <string.h>
#include <math.h>

#define MAXV 32
#define MAXE 16

static int find_root(int *parent, double *weight, int x, double *pot) {
    int path[MAXV];
    int len = 0;
    int cur = x;
    while (parent[cur] != cur) {
        path[len++] = cur;
        cur = parent[cur];
    }
    int root = cur;
    double total = 1.0;
    for (int i = 0; i < len; i++) total *= weight[path[i]];
    double prefix = 1.0;
    for (int i = 0; i < len; i++) {
        double w = weight[path[i]];
        weight[path[i]] = total / prefix;
        prefix *= w;
        parent[path[i]] = root;
    }
    *pot = total;
    return root;
}

static int check_contradictions(char names_a[][8], char names_b[][8],
                                double *values, int m) {
    char ids[MAXV][8];
    int parent[MAXV];
    double weight[MAXV];
    int nvars = 0;
    for (int i = 0; i < m; i++) {
        int idx[2];
        char *pair[2] = {names_a[i], names_b[i]};
        for (int s = 0; s < 2; s++) {
            idx[s] = -1;
            for (int j = 0; j < nvars; j++) {
                if (strcmp(ids[j], pair[s]) == 0) idx[s] = j;
            }
            if (idx[s] == -1) {
                strcpy(ids[nvars], pair[s]);
                parent[nvars] = nvars;
                weight[nvars] = 1.0;
                idx[s] = nvars++;
            }
        }
        double pot_a, pot_b;
        int root_a = find_root(parent, weight, idx[0], &pot_a);
        int root_b = find_root(parent, weight, idx[1], &pot_b);
        if (root_a == root_b) {
            if (fabs((pot_a / pot_b) / values[i] - 1.0) > 0.00001) return 1;
        } else {
            parent[root_a] = root_b;
            weight[root_a] = values[i] * pot_b / pot_a;
        }
    }
    return 0;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    double table[5] = {0.25, 0.5, 1.0, 2.0, 4.0};
    long long seed = 2307;
    long long check = 0;
    for (int c = 0; c < 20000; c++) {
        long long n = 2 + next_random(&seed) % 8;
        long long m = next_random(&seed) % 16;
        char names_a[MAXE][8], names_b[MAXE][8];
        double values[MAXE];
        for (long long i = 0; i < m; i++) {
            long long a = next_random(&seed) % n;
            long long b = next_random(&seed) % n;
            snprintf(names_a[i], 8, "v%lld", a);
            snprintf(names_b[i], 8, "v%lld", b);
            values[i] = table[next_random(&seed) % 5];
        }
        long long got = check_contradictions(names_a, names_b, values, (int)m);
        check = (check * 131 + got) % 1000000007;
    }
    printf("20000 random cases: checksum %lld\n", check);
    return 0;
}
