// LeetCode #3105 bench -- the ★ arm's mirror: one pass keeping the
// lengths of the strictly rising and strictly falling runs ending at
// each value.
package main

import "fmt"

func longestMonotonicSubarray(nums []int64) int64 {
	rising, falling, best := int64(1), int64(1), int64(1)
	for i := 1; i < len(nums); i++ {
		if nums[i] > nums[i-1] {
			rising++
			falling = 1
		} else if nums[i] < nums[i-1] {
			falling++
			rising = 1
		} else {
			rising = 1
			falling = 1
		}
		best = max(best, rising, falling)
	}
	return best
}

var seed int64 = 3105

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size := 12, 1000000
	cases := make([][]int64, 0, count)
	for r := 0; r < count; r++ {
		// a walk that steps up with chance (50 + r) in 100, else down,
		// level one time in 20
		nums := make([]int64, 1, size)
		for j := 1; j < size; j++ {
			roll := nextRandom() % 100
			step := int64(-1)
			if roll < 5 {
				step = 0
			} else if roll < int64(55+r) {
				step = 1
			}
			nums = append(nums, nums[j-1]+step)
		}
		cases = append(cases, nums)
	}
	check := int64(0)
	for _, nums := range cases {
		check = (check*31 + longestMonotonicSubarray(nums)) % 1000000007
	}
	fmt.Printf("%d walks of %d values: checksum %d\n", count, size, check)
}
