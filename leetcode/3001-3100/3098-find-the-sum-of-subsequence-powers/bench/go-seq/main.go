// LeetCode #3098 bench -- the ★ arm's mirror: for each distinct gap d,
// the subsequences of length k with every neighbour at least d apart
// counted by a prefix-summed DP, the power-exactly-d count the
// difference of neighbouring thresholds.
package main

import (
	"fmt"
	"sort"
)

const mod = 1000000007

func atLeast(sorted []int64, k int64, d int64) int64 {
	n := len(sorted)
	ways := make([]int64, n)
	for i := range ways {
		ways[i] = 1
	}
	for step := int64(1); step < k; step++ {
		longer := make([]int64, n)
		reach := 0
		prefix := int64(0)
		for i := 0; i < n; i++ {
			for reach < i && sorted[i]-sorted[reach] >= d {
				prefix = (prefix + ways[reach]) % mod
				reach++
			}
			longer[i] = prefix
		}
		ways = longer
	}
	total := int64(0)
	for _, w := range ways {
		total = (total + w) % mod
	}
	return total
}

func sumOfPowers(nums []int64, k int64) int64 {
	sorted := append([]int64(nil), nums...)
	sort.Slice(sorted, func(a, b int) bool { return sorted[a] < sorted[b] })
	n := len(sorted)
	gaps := make([]int64, 0, n*(n-1)/2)
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			gaps = append(gaps, sorted[j]-sorted[i])
		}
	}
	sort.Slice(gaps, func(a, b int) bool { return gaps[a] < gaps[b] })
	distinct := gaps[:0]
	for _, g := range gaps {
		if len(distinct) == 0 || distinct[len(distinct)-1] != g {
			distinct = append(distinct, g)
		}
	}
	total, above := int64(0), int64(0)
	for i := len(distinct) - 1; i >= 0; i-- {
		d := distinct[i]
		here := atLeast(sorted, k, d)
		total = (total + d%mod*((here-above+mod)%mod)) % mod
		above = here
	}
	return total
}

var seed int64 = 3098

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size := 30, 50
	nums := make([][]int64, count)
	for c := 0; c < count; c++ {
		nums[c] = make([]int64, size)
		for j := 0; j < size; j++ {
			high := nextRandom()
			low := nextRandom()
			nums[c][j] = (high*32768+low)%200000001 - 100000000
		}
	}
	check := int64(0)
	for c := 0; c < count; c++ {
		check = (check*31 + sumOfPowers(nums[c], int64(2+c))) % mod
	}
	fmt.Printf("%d arrays of %d values: checksum %d\n", count, size, check)
}
