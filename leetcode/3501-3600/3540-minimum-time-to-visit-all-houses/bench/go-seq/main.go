// LeetCode #3540 bench -- Go: the star arm
// (prefix sums in both directions, O(1)
// per leg) on 6000 cases generated in the
// loop from the LCG (seed 3540). Each case
// has n = 1000 houses and 1000 queries:
// the 1000 forward edges, then the 1000
// backward edges, are each 1 + 3 * draw
// (draw = seed / 65536 after advancing
// seed = (seed * 1103515245 + 12345) %
// 2147483648, so edges lie in 1..=98302),
// and each query is draw % 1000, bumped by
// one modulo 1000 when it would repeat the
// previous house (house 0 before the first
// query). Generation is inside the timed
// region. The checksum folds in every
// answer as check = (check * 131 + got) %
// 1000000007.
package main

import "fmt"

func minTime(forward, backward, queries []int64) int64 {
	n := int64(len(forward))
	prefF := make([]int64, n+1)
	prefB := make([]int64, n+1)
	for i := int64(0); i < n; i++ {
		prefF[i+1] = prefF[i] + forward[i]
		prefB[i+1] = prefB[i] + backward[i]
	}
	totalF := prefF[n]
	totalB := prefB[n]
	var cur int64
	var total int64
	for _, t := range queries {
		var costF int64
		if t >= cur {
			costF = prefF[t] - prefF[cur]
		} else {
			costF = prefF[t] + totalF - prefF[cur]
		}
		var costB int64
		if cur >= t {
			costB = prefB[cur+1] - prefB[t+1]
		} else {
			costB = prefB[cur+1] + totalB - prefB[t+1]
		}
		if costF < costB {
			total += costF
		} else {
			total += costB
		}
		cur = t
	}
	return total
}

func main() {
	var seed int64 = 3540
	var check int64
	for c := 0; c < 6000; c++ {
		forward := make([]int64, 0, 1000)
		backward := make([]int64, 0, 1000)
		queries := make([]int64, 0, 1000)
		for i := 0; i < 1000; i++ {
			seed = (seed*1103515245 + 12345) % 2147483648
			forward = append(forward, 1+(seed/65536)*3)
		}
		for i := 0; i < 1000; i++ {
			seed = (seed*1103515245 + 12345) % 2147483648
			backward = append(backward, 1+(seed/65536)*3)
		}
		var prev int64
		for i := 0; i < 1000; i++ {
			seed = (seed*1103515245 + 12345) % 2147483648
			q := (seed / 65536) % 1000
			if q == prev {
				q = (q + 1) % 1000
			}
			queries = append(queries, q)
			prev = q
		}
		check = (check*131 + minTime(forward, backward, queries)) % 1000000007
	}
	fmt.Printf("6000 cases: checksum %d\n", check)
}
