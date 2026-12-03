// LeetCode #3250 -- dp[j] counts the ways to fill the pair up to i with
// arr1[i] = j. arr1 never falls, so arr1[i - 1] <= j; arr2 never
// rises, so nums[i - 1] - arr1[i - 1] >= nums[i] - j, that is arr1[i -
// 1] <= j - nums[i] + nums[i - 1]. Both bounds make each new dp[j] a
// prefix sum of the last row, taken from a running total. O(n m) for m
// the largest value
package main

import "fmt"

const mod = 1000000007

var seed int64 = 3250

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func countOfPairs(nums []int64) int64 {
	m := int64(0)
	for _, v := range nums {
		if v > m {
			m = v
		}
	}
	// the first value: arr1[0] anything from 0 to nums[0]
	dp := make([]int64, m+1)
	for j := int64(0); j <= m; j++ {
		if j <= nums[0] {
			dp[j] = 1
		}
	}
	for i := 1; i < len(nums); i++ {
		prefix := make([]int64, m+2)
		for j := int64(0); j <= m; j++ {
			prefix[j+1] = (prefix[j] + dp[j]) % mod
		}
		rise := nums[i] - nums[i-1]
		if rise < 0 {
			rise = 0
		}
		for j := int64(0); j <= m; j++ {
			// arr1[i - 1] runs from 0 to j - rise, and j may not pass nums[i]
			if j > nums[i] || j < rise {
				dp[j] = 0
			} else {
				dp[j] = prefix[j-rise+1]
			}
		}
	}
	total := int64(0)
	for _, ways := range dp {
		total = (total + ways) % mod
	}
	return total
}

func main() {
	// 300 arrays of 2000 values from 1 to 50, the constraints' most, each
	// starting at 50 and falling by one at random about every 50 steps,
	// never below 1, so that no array is without pairs; all drawn before
	// any is counted
	arrays := make([][]int64, 300)
	for a := range arrays {
		nums := []int64{50}
		for len(nums) < 2000 {
			v := nums[len(nums)-1]
			if nextRandom()%50 == 0 {
				v--
			}
			if v < 1 {
				v = 1
			}
			nums = append(nums, v)
		}
		arrays[a] = nums
	}
	total, check := int64(0), int64(0)
	for _, nums := range arrays {
		ways := countOfPairs(nums)
		total = (total + ways) % mod
		check = (check*31 + ways) % mod
	}
	fmt.Printf("300 arrays of 2000 values: ways sum %d, checksum %d\n", total, check)
}
