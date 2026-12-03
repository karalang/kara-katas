// LeetCode #3281 -- the bench, in Go, the same as score.kara: binary
// search on the score, each gap checked by the greedy that puts each
// number as low as it may among the sorted starts.
package main

import (
	"fmt"
	"sort"
)

func fits(start []int64, d, gap int64) bool {
	last := start[0]
	for i := 1; i < len(start); i++ {
		here := last + gap
		if start[i] > here {
			here = start[i]
		}
		if here > start[i]+d {
			return false
		}
		last = here
	}
	return true
}

func maxPossibleScore(start []int64, d int64) int64 {
	sorted := append([]int64(nil), start...)
	sort.Slice(sorted, func(a, b int) bool { return sorted[a] < sorted[b] })
	n := int64(len(sorted))
	low := int64(0)
	high := (sorted[n-1] + d - sorted[0]) / (n - 1)
	for low < high {
		middle := (low + high + 1) / 2
		if fits(sorted, d, middle) {
			low = middle
		} else {
			high = middle - 1
		}
	}
	return low
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 20 arrays of 100000 starts below 2^30, the constraints' most, each
	// with a d below 2^30, all drawn before any is answered
	seed := int64(3281)
	starts := [][]int64{}
	ds := []int64{}
	for r := 0; r < 20; r++ {
		start := make([]int64, 100000)
		for i := range start {
			hi := nextRandom(&seed)
			start[i] = hi*32768 + nextRandom(&seed)
		}
		starts = append(starts, start)
		hi := nextRandom(&seed)
		ds = append(ds, hi*32768+nextRandom(&seed))
	}
	var total, check int64
	for r := 0; r < 20; r++ {
		score := maxPossibleScore(starts[r], ds[r])
		total += score
		check = (check*31 + score) % 1000000007
	}
	fmt.Printf("20 arrays of 100000 starts: score sum %d, checksum %d\n", total, check)
}
