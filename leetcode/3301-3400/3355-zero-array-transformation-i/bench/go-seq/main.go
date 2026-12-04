// LeetCode #3355 -- the bench in Go, the ★ arm: a difference array of the
// ranges, its running sum the reach of each place, and every place
// needing at least its value.
package main

import "fmt"

func isZeroArray(nums []int64, queries [][]int64) bool {
	n := len(nums)
	delta := make([]int64, n+1)
	for _, q := range queries {
		delta[q[0]]++
		delta[q[1]+1]--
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

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 10^5 random ranges over 10^5 places, the constraints' most, drawn
	// once, and each value its place's reach; then 400 rounds, each setting
	// one place to its reach plus 0 or 1 by turns and answering again
	seed := int64(3355)
	const n = 100000
	queries := make([][]int64, 0, n)
	for j := 0; j < n; j++ {
		a := nextRandom(&seed) % n
		b := nextRandom(&seed) % n
		queries = append(queries, []int64{min(a, b), max(a, b)})
	}
	delta := make([]int64, n+1)
	for _, q := range queries {
		delta[q[0]]++
		delta[q[1]+1]--
	}
	exact := make([]int64, n)
	var reach int64
	for i := 0; i < n; i++ {
		reach += delta[i]
		exact[i] = reach
	}
	nums := append([]int64(nil), exact...)
	var trues, check int64
	for r := int64(0); r < 400; r++ {
		at := r * 7919 % n
		nums[at] = exact[at] + r%2
		var got int64
		if isZeroArray(nums, queries) {
			got = 1
		}
		nums[at] = exact[at]
		trues += got
		check = (check*31 + got + 1) % 1000000007
	}
	fmt.Printf("400 rounds over 100000 ranges: %d true, checksum %d\n", trues, check)
}
