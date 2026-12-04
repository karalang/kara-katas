// LeetCode #3349 -- the bench in Go, the ★ arm: run lengths `up[i]` of
// the strictly increasing run ending at `i`, and two adjacent subarrays
// of length `k`, the first ending at `i`, when `up[i]` and `up[i + k]`
// reach `k`.
package main

import "fmt"

func hasIncreasingSubarrays(nums []int64, k int) bool {
	n := len(nums)
	up := make([]int, n)
	for i := range up {
		up[i] = 1
	}
	for i := 1; i < n; i++ {
		if nums[i] > nums[i-1] {
			up[i] = up[i-1] + 1
		}
	}
	for i := k - 1; i < n-k; i++ {
		if up[i] >= k && up[i+k] >= k {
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
	// 14000 arrays of 100 values, the constraints' most, all drawn before
	// any is answered, rising in steps 1 time in 1 to 6; each asked for
	// every k from 1 to 50
	seed := int64(3349)
	arrays := [][]int64{}
	for a := 0; a < 14000; a++ {
		rise := 1 + nextRandom(&seed)%6
		nums := []int64{nextRandom(&seed)%21 - 10}
		for i := 1; i < 100; i++ {
			var step int64
			if nextRandom(&seed)%rise == 0 {
				step = -(nextRandom(&seed) % 10)
			} else {
				step = 1 + nextRandom(&seed)%10
			}
			nums = append(nums, nums[i-1]+step)
		}
		arrays = append(arrays, nums)
	}
	var yes, check int64
	for _, nums := range arrays {
		for k := 1; k <= 50; k++ {
			found := hasIncreasingSubarrays(nums, k)
			if found {
				yes++
				check = (check*3 + 2) % 1000000007
			} else {
				check = (check*3 + 1) % 1000000007
			}
		}
	}
	fmt.Printf("%d arrays of 100 values, every k: %d true, checksum %d\n", len(arrays), yes, check)
}
