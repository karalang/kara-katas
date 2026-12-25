// LeetCode #3550 bench -- Go: the star
// arm (first index whose value's digit
// sum equals it, else -1) on 60000
// arrays of length 100 generated in
// the loop from the LCG (seed 3550).
// Each case draws a kind first, then
// 100 values in 0..1000; a value in
// the first 28 positions that would
// match its index is bumped by one
// (mod 1001), so the first 28
// positions never match, and indices
// past 27 never can (digit sums are
// at most 27). When the kind draw is
// 0 mod 10 a 999 is planted at index
// 27, the latest possible match; the
// other nine cases in ten scan the
// whole array and answer -1.
// Generation is inside the timed
// region. The checksum folds in every
// answer as check = (check * 131 +
// got + 2) % 1000000007.

package main

import "fmt"

func digitSum(x int64) int64 {
	var total int64
	for x > 0 {
		total += x % 10
		x /= 10
	}
	return total
}

func smallestIndex(nums []int64) int64 {
	for i, x := range nums {
		if digitSum(x) == int64(i) {
			return int64(i)
		}
	}
	return -1
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) %
		2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3550
	var check int64
	for c := 0; c < 60000; c++ {
		kind := nextRandom(&seed) % 10
		nums := make([]int64, 0, 100)
		for i := int64(0); i < 100; i++ {
			v := nextRandom(&seed) % 1001
			if i < 28 && digitSum(v) == i {
				v = (v + 1) % 1001
			}
			nums = append(nums, v)
		}
		if kind == 0 {
			nums[27] = 999
		}
		got := smallestIndex(nums)
		check = (check*131 + got + 2) %
			1000000007
	}
	fmt.Printf("60000 cases: checksum %d\n",
		check)
}
