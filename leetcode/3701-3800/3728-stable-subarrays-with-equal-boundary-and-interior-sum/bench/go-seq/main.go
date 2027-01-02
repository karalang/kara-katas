// Bench for LeetCode #3728: the star
// arm on 5000 cases generated in the
// loop, each a length-200 capacity
// with values -3..3 (draw % 7 - 3),
// from the LCG seeded 3728 (state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536),
// continuing across cases. Each case
// runs the prefix-sum plus delayed-
// insert hash map count; generation
// is inside the timed region for
// every implementation. The sink
// folds each answer with
// fold(check, ans) = ((check * 131 +
// ans) % 1000000007 + 1000000007) %
// 1000000007 and prints "5000 cases:
// checksum N". Untested: no Go toolchain here.
//
package main

import "fmt"

func countStableSubarrays(capacity []int64) int64 {
	n := len(capacity)
	pref := make([]int64, n+1)
	for i := 0; i < n; i++ {
		pref[i+1] = pref[i] + capacity[i]
	}
	counts := make(map[[2]int64]int64)
	var ans int64 = 0
	for r := 0; r < n; r++ {
		if r >= 2 {
			l := r - 2
			key := [2]int64{capacity[l],
				capacity[l] + pref[l+1]}
			counts[key]++
		}
		ans += counts[[2]int64{capacity[r], pref[r]}]
	}
	return ans
}

func main() {
	var seed int64 = 3728
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	var check int64 = 0
	for c := 0; c < 5000; c++ {
		capacity := make([]int64, 200)
		for t := 0; t < 200; t++ {
			capacity[t] = next()%7 - 3
		}
		check = ((check*131+
			countStableSubarrays(capacity))%1000000007 +
			1000000007) % 1000000007
	}
	fmt.Printf("5000 cases: checksum %d\n", check)
}
