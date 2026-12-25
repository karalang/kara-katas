// Bench for LeetCode #3576: the star arm on
// 30 cases of n = 100000 with k = 50000,
// generated in the loop from the LCG (seed
// 3576, continuing across cases): each
// value is 1 - 2 * (draw % 2), so 1 or -1
// with equal chance, and the budget sits at
// the mean forced-flip count, so about half
// the cases answer true. Generation is
// inside the timed region for every
// implementation. The sink folds every
// answer as a bit, got = 1 for true and 0
// for false, as check = (check * 131 + got
// % 1000000007) % 1000000007 and prints "30
// cases: checksum N".

package main

import "fmt"

func canMakeEqual(nums []int64, k int64) bool {
	n := len(nums)
	if n <= 1 {
		return true
	}
	for _, target := range []int64{1, -1} {
		carry := false
		var ops int64
		for i := 0; i < n-1; i++ {
			eff := nums[i]
			if carry {
				eff = -nums[i]
			}
			if eff != target {
				ops++
				carry = true
			} else {
				carry = false
			}
		}
		last := nums[n-1]
		if carry {
			last = -nums[n-1]
		}
		if last == target && ops <= k {
			return true
		}
	}
	return false
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(3576)
	var check int64
	for c := 0; c < 30; c++ {
		nums := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			nums = append(nums,
				1-2*(nextRandom(&seed)%2))
		}
		var got int64
		if canMakeEqual(nums, 50000) {
			got = 1
		}
		check = (check*131 + got%1000000007) % 1000000007
	}
	fmt.Printf("30 cases: checksum %d\n", check)
}
