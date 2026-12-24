// LeetCode #3423 bench -- Go: the star arm
// (adjacent pairs plus the wrap pair) on 100 arrays
// from the LCG, each 100000 values in -1000..1000,
// far beyond the constraint box (n <= 100, values
// +-100) so the scan is measurable. The checksum
// folds in each answer. Generation is inside the
// timed region.
package main

import "fmt"

func maxAdjacentDistance(nums []int64) int64 {
	n := len(nums)
	if n < 2 {
		return 0
	}
	var best int64
	for i := 0; i+1 < n; i++ {
		d := nums[i+1] - nums[i]
		if d < 0 {
			d = -d
		}
		if d > best {
			best = d
		}
	}
	wrap := nums[0] - nums[n-1]
	if wrap < 0 {
		wrap = -wrap
	}
	if wrap > best {
		best = wrap
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3423
	var check int64
	for q := 0; q < 100; q++ {
		nums := make([]int64, 0, 100000)
		for v := 0; v < 100000; v++ {
			nums = append(nums, nextRandom(&seed)%2001-1000)
		}
		got := maxAdjacentDistance(nums)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("100 queries: checksum %d\n", check)
}
