// LeetCode #3433 bench -- C: the star arm (sort
// by timestamp with OFFLINE first at ties, a
// return-time array, a lazy ALL counter, HERE
// scanning return times; events are string triples
// as in the other mirrors, sorted through an index
// array whose comparator parses the timestamps)
// on 100 queries from the LCG, each 50 users and
// 1000 events generated in nondecreasing time with
// OFFLINE only for a user online then. The
// checksum folds in every count. Generation is
// inside the timed region.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define USERS 50
#define EVENTS 1000

static char ev[EVENTS][3][32];
static int order_idx[EVENTS];

static int cmp_events(const void *pa, const void *pb) {
    int a = *(const int *)pa;
    int b = *(const int *)pb;
    long long ta = atoll(ev[a][1]);
    long long tb = atoll(ev[b][1]);
    if (ta != tb) {
        return ta < tb ? -1 : 1;
    }
    int a_off = strcmp(ev[a][0], "OFFLINE") == 0;
    int b_off = strcmp(ev[b][0], "OFFLINE") == 0;
    if (a_off == b_off) {
        return 0;
    }
    return a_off ? -1 : 1;
}

static void count_mentions_per_user(long long *ans) {
    for (int i = 0; i < EVENTS; i++) {
        order_idx[i] = i;
    }
    qsort(order_idx, EVENTS, sizeof(int), cmp_events);
    long long back[USERS];
    for (int i = 0; i < USERS; i++) {
        ans[i] = 0;
        back[i] = 0;
    }
    long long all_lazy = 0;
    for (int n = 0; n < EVENTS; n++) {
        int e = order_idx[n];
        long long t = atoll(ev[e][1]);
        if (strcmp(ev[e][0], "OFFLINE") == 0) {
            back[atoi(ev[e][2])] = t + 60;
        } else {
            char buf[32];
            strcpy(buf, ev[e][2]);
            char *save = NULL;
            for (char *tok = strtok_r(buf, " ", &save); tok != NULL;
                 tok = strtok_r(NULL, " ", &save)) {
                if (strcmp(tok, "ALL") == 0) {
                    all_lazy += 1;
                } else if (strcmp(tok, "HERE") == 0) {
                    for (int i = 0; i < USERS; i++) {
                        if (back[i] <= t) {
                            ans[i] += 1;
                        }
                    }
                } else {
                    ans[atoi(tok + 2)] += 1;
                }
            }
        }
    }
    for (int i = 0; i < USERS; i++) {
        ans[i] += all_lazy;
    }
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static void gen_case(long long *seed) {
    long long back[USERS];
    for (int i = 0; i < USERS; i++) {
        back[i] = 0;
    }
    long long t = 0;
    for (int n = 0; n < EVENTS; n++) {
        t += next_random(seed) % 30;
        long long kind = next_random(seed) % 4;
        long long cand = next_random(seed) % USERS;
        long long mtype = next_random(seed) % 3;
        long long k = 1 + next_random(seed) % 3;
        long long toks_all[3];
        for (int j = 0; j < 3; j++) {
            toks_all[j] = next_random(seed) % USERS;
        }
        if (kind == 0 && back[cand] <= t) {
            strcpy(ev[n][0], "OFFLINE");
            snprintf(ev[n][1], 32, "%lld", t);
            snprintf(ev[n][2], 32, "%lld", cand);
            back[cand] = t + 60;
        } else {
            strcpy(ev[n][0], "MESSAGE");
            snprintf(ev[n][1], 32, "%lld", t);
            if (mtype == 0) {
                strcpy(ev[n][2], "ALL");
            } else if (mtype == 1) {
                strcpy(ev[n][2], "HERE");
            } else {
                ev[n][2][0] = '\0';
                for (long long j = 0; j < k; j++) {
                    char piece[16];
                    snprintf(piece, 16, "%sid%lld", j == 0 ? "" : " ",
                             toks_all[j]);
                    strcat(ev[n][2], piece);
                }
            }
        }
    }
}

int main(void) {
    long long seed = 3433;
    long long check = 0;
    long long ans[USERS];
    for (int q = 0; q < 100; q++) {
        gen_case(&seed);
        count_mentions_per_user(ans);
        for (int i = 0; i < USERS; i++) {
            check = (check * 131 + ans[i] + 1) % 1000000007;
        }
    }
    printf("100 queries: checksum %lld\n", check);
    return 0;
}
