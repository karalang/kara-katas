// LeetCode #3356 -- the bench in Go, the ★ arm: a binary search on the
// number of queries used, each guess checked with a difference array of
// the first k queries' values; -1 when all of them fall short.
package main

import "fmt"

func covered(nums []int64, queries [][]int64, k int) bool {
	n := len(nums)
	delta := make([]int64, n+1)
	for _, q := range queries[:k] {
		delta[q[0]] += q[2]
		delta[q[1]+1] -= q[2]
	}
	var reach int64
	for i := 0; i < n; i++ {
		reach += delta[i]
		if reach < nums[i] {
			return false
		}
	}
	return true
}

func minZeroArray(nums []int64, queries [][]int64) int64 {
	if !covered(nums, queries, len(queries)) {
		return -1
	}
	lo, hi := 0, len(queries)
	for lo < hi {
		mid := (lo + hi) / 2
		if covered(nums, queries, mid) {
			hi = mid
		} else {
			lo = mid + 1
		}
	}
	return int64(lo)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 10^5 random ranges of values 1 to 5 over 10^5 places, the
	// constraints' most, drawn once; then 24 rounds, the r-th with the
	// values the reach of the first 4000 * r ranges, less one at every
	// other place
	seed := int64(3356)
	const n = 100000
	queries := make([][]int64, 0, n)
	for j := 0; j < n; j++ {
		a := nextRandom(&seed) % n
		b := nextRandom(&seed) % n
		v := 1 + nextRandom(&seed)%5
		queries = append(queries, []int64{min(a, b), max(a, b), v})
	}
	var total, check int64
	for r := int64(1); r <= 24; r++ {
		delta := make([]int64, n+1)
		for _, q := range queries[:4000*r] {
			delta[q[0]] += q[2]
			delta[q[1]+1] -= q[2]
		}
		nums := make([]int64, 0, n)
		var reach int64
		for i := int64(0); i < n; i++ {
			reach += delta[i]
			nums = append(nums, max(0, reach-(i+r)%2))
		}
		got := minZeroArray(nums, queries)
		total += got
		check = (check*31 + got + 1) % 1000000007
	}
	fmt.Printf("24 rounds over 100000 ranges: sum %d, checksum %d\n", total, check)
}
