// LeetCode #3350 -- the bench in Go, the ★ arm: the run so far and the
// run before it, each run offering `run / 2` and `min(previous, run)`.
package main

import "fmt"

func maxIncreasingSubarrays(nums []int64) int64 {
	var best, previous int64
	current := int64(1)
	for i := 1; i < len(nums); i++ {
		if nums[i] > nums[i-1] {
			current++
		} else {
			previous = current
			current = 1
		}
		best = max(best, max(current/2, min(previous, current)))
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 48 arrays of 200000 values, the constraints' most, all drawn before
	// any is answered: each a walk that falls 1 time in 2 to 2^13
	seed := int64(3350)
	arrays := [][]int64{}
	for a := 0; a < 48; a++ {
		fall := int64(1) << (1 + a%13)
		nums := make([]int64, 0, 200000)
		nums = append(nums, nextRandom(&seed)%1000)
		for i := 1; i < 200000; i++ {
			r := nextRandom(&seed)
			var step int64
			if r%fall == 0 {
				step = -(r % 50)
			} else {
				step = 1 + r%50
			}
			nums = append(nums, nums[i-1]+step)
		}
		arrays = append(arrays, nums)
	}
	var total, check int64
	for _, nums := range arrays {
		k := maxIncreasingSubarrays(nums)
		total += k
		check = (check*31 + k) % 1000000007
	}
	fmt.Printf("%d arrays of 200000 values: sum %d, checksum %d\n", len(arrays), total, check)
}
