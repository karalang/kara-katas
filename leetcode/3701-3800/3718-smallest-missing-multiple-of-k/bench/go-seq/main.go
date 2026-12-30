// Bench for LeetCode #3718: the star
// arm on 6000 cases generated in the
// loop, each 100 values in 1..100 and a
// k in 1..20 from the LCG seeded 3718
// (state = (state * 1103515245 + 12345)
// % 2147483648, draw = state / 65536),
// continuing across cases; k is drawn
// after the values. Each case builds a
// set of the values and walks the
// multiples of k to the first missing
// one; generation is inside the timed
// region for every implementation. The
// sink folds each answer with
// fold(check, ans) = (check * 131 + ans)
// % 1000000007 and prints
// "6000 cases: checksum N".
// Untested: no Go toolchain here.

package main

import "fmt"

func smallestMissingMultiple(nums []int64, k int64) int64 {
	seen := make(map[int64]bool)
	for _, x := range nums {
		seen[x] = true
	}
	m := k
	for seen[m] {
		m += k
	}
	return m
}

func main() {
	var seed int64 = 3718
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	var check int64 = 0
	for c := 0; c < 6000; c++ {
		nums := make([]int64, 0, 100)
		for t := 0; t < 100; t++ {
			nums = append(nums, 1+next()%100)
		}
		k := 1 + next()%20
		check = (check*131 + smallestMissingMultiple(nums, k)) % 1000000007
	}
	fmt.Printf("6000 cases: checksum %d\n", check)
}
