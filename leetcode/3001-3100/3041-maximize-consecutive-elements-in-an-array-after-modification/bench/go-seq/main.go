// LeetCode #3041: Maximize Consecutive Elements in an Array After
// Modification -- the bench twin of chain.kara: the values sorted, then
// for each value a, the run ending at a + 1 by raising it extends the
// run ending at a, and the run ending at a by keeping it extends the
// run ending at a - 1, a + 1 first. Runs kept in a map.
package main

import (
	"fmt"
	"sort"
)

func maxSelectedElements(nums []int64) int64 {
	sorted := append([]int64(nil), nums...)
	sort.Slice(sorted, func(i, j int) bool { return sorted[i] < sorted[j] })
	run := map[int64]int64{}
	var best int64
	for _, a := range sorted {
		raised := run[a] + 1
		run[a+1] = raised
		kept := run[a-1] + 1
		run[a] = kept
		best = max(best, raised, kept)
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, size = 50, 100000
	seed := int64(3041)
	cases := make([][]int64, count)
	for c := range cases {
		cases[c] = make([]int64, size)
		for i := range cases[c] {
			cases[c][i] = 1 + nextRandom(&seed)%150000
		}
	}
	var check int64
	for _, nums := range cases {
		check = (check*31 + maxSelectedElements(nums)) % 1000000007
	}
	fmt.Printf("%d arrays of %d values: checksum %d\n", count, size, check)
}
