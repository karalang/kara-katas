// LeetCode #3101 bench -- the ★ arm's mirror: a running alternating run
// length, reset to 1 wherever two neighbours match, added up.
package main

import "fmt"

func countAlternatingSubarrays(nums []int64) int64 {
	run, total := int64(0), int64(0)
	for i := range nums {
		if i > 0 && nums[i] != nums[i-1] {
			run++
		} else {
			run = 1
		}
		total += run
	}
	return total
}

var seed int64 = 3101

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size := 16, 1000000
	cases := make([][]int64, 0, count)
	for r := 0; r < count; r++ {
		// each value flipped from the last with chance (90 + r) in 100
		nums := make([]int64, 1, size)
		for j := 1; j < size; j++ {
			last := nums[j-1]
			if nextRandom()%100 < int64(90+r) {
				nums = append(nums, 1-last)
			} else {
				nums = append(nums, last)
			}
		}
		cases = append(cases, nums)
	}
	check := int64(0)
	for _, nums := range cases {
		check = (check*31 + countAlternatingSubarrays(nums)) % 1000000007
	}
	fmt.Printf("%d arrays of %d values: checksum %d\n", count, size, check)
}
