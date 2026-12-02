// LeetCode #2968: Apply Operations to Maximize Frequency Score -- Go
// mirror of score.kara (★): the numbers sorted, and two pointers over
// them, the left moving in while moving the run to its median costs more
// than k, each cost read from prefix sums.
package main

import (
	"fmt"
	"sort"
)

func maxFrequencyScore(nums []int64, k int64) int64 {
	sorted := append([]int64(nil), nums...)
	sort.Slice(sorted, func(a, b int) bool { return sorted[a] < sorted[b] })
	prefix := make([]int64, len(sorted)+1)
	for i, x := range sorted {
		prefix[i+1] = prefix[i] + x
	}
	cost := func(l, r int) int64 {
		m := (l + r) / 2
		return sorted[m]*int64(m-l) - (prefix[m] - prefix[l]) + (prefix[r+1] - prefix[m+1]) - sorted[m]*int64(r-m)
	}
	best, left := 0, 0
	for right := range sorted {
		for cost(left, right) > k {
			left++
		}
		best = max(best, right-left+1)
	}
	return int64(best)
}

var seed int64 = 2968

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 2000, 5
	cases := make([][]int64, count)
	ks := make([]int64, count)
	for c := 0; c < count; c++ {
		cases[c] = make([]int64, 1000)
		for i := range cases[c] {
			hi := nextRandom()
			cases[c][i] = 1 + (hi*32768+nextRandom())%1000000
		}
		hi := nextRandom()
		ks[c] = (hi*32768 + nextRandom()) % 100000000
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := 0; c < count; c++ {
			check = (check*31 + maxFrequencyScore(cases[c], ks[c]) + round) % 1000000007
		}
	}
	fmt.Printf("%d arrays of 1000 numbers, %d rounds: checksum %d\n", count, rounds, check)
}
