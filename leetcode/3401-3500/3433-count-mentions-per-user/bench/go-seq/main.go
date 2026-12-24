// LeetCode #3433 bench -- Go: the star arm (sort
// by timestamp with OFFLINE first at ties, a
// return-time array, a lazy ALL counter, HERE
// scanning return times) on 100 queries from the
// LCG, each 50 users and 1000 events generated in
// nondecreasing time with OFFLINE only for a user
// online then. The checksum folds in every count.
// Generation is inside the timed region.
package main

import (
	"fmt"
	"sort"
	"strconv"
	"strings"
)

func countMentionsPerUser(numberOfUsers int64, events [][]string) []int64 {
	ev := make([][]string, len(events))
	copy(ev, events)
	sort.Slice(ev, func(a, b int) bool {
		ta, _ := strconv.ParseInt(ev[a][1], 10, 64)
		tb, _ := strconv.ParseInt(ev[b][1], 10, 64)
		if ta != tb {
			return ta < tb
		}
		return ev[a][0] == "OFFLINE" && ev[b][0] != "OFFLINE"
	})
	ans := make([]int64, numberOfUsers)
	back := make([]int64, numberOfUsers)
	var allLazy int64
	for _, e := range ev {
		t, _ := strconv.ParseInt(e[1], 10, 64)
		if e[0] == "OFFLINE" {
			u, _ := strconv.ParseInt(e[2], 10, 64)
			back[u] = t + 60
		} else {
			for _, tok := range strings.Split(e[2], " ") {
				if tok == "ALL" {
					allLazy++
				} else if tok == "HERE" {
					for i := int64(0); i < numberOfUsers; i++ {
						if back[i] <= t {
							ans[i]++
						}
					}
				} else {
					u, _ := strconv.ParseInt(tok[2:], 10, 64)
					ans[u]++
				}
			}
		}
	}
	for i := range ans {
		ans[i] += allLazy
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func genCase(seed *int64, users int64, nEvents int64) [][]string {
	ev := make([][]string, 0, nEvents)
	back := make([]int64, users)
	var t int64
	for n := int64(0); n < nEvents; n++ {
		t += nextRandom(seed) % 30
		kind := nextRandom(seed) % 4
		cand := nextRandom(seed) % users
		mtype := nextRandom(seed) % 3
		k := 1 + nextRandom(seed) % 3
		toksAll := [3]int64{
			nextRandom(seed) % users,
			nextRandom(seed) % users,
			nextRandom(seed) % users,
		}
		if kind == 0 && back[cand] <= t {
			ev = append(ev, []string{"OFFLINE", strconv.FormatInt(t, 10), strconv.FormatInt(cand, 10)})
			back[cand] = t + 60
		} else {
			var mentions string
			if mtype == 0 {
				mentions = "ALL"
			} else if mtype == 1 {
				mentions = "HERE"
			} else {
				parts := make([]string, 0, k)
				for j := int64(0); j < k; j++ {
					parts = append(parts, fmt.Sprintf("id%d", toksAll[j]))
				}
				mentions = strings.Join(parts, " ")
			}
			ev = append(ev, []string{"MESSAGE", strconv.FormatInt(t, 10), mentions})
		}
	}
	return ev
}

func main() {
	var seed int64 = 3433
	var check int64
	for q := 0; q < 100; q++ {
		ev := genCase(&seed, 50, 1000)
		ans := countMentionsPerUser(50, ev)
		for _, x := range ans {
			check = (check*131 + x + 1) % 1000000007
		}
	}
	fmt.Printf("100 queries: checksum %d\n", check)
}
