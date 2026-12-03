// LeetCode #3251 -- one row of counts by the value of arr1[i], updated
// in place. arr1 may not fall and arr2 may not rise, which together say
// arr1[i - 1] <= arr1[i] - rise for rise the larger of nums[i] -
// nums[i - 1] and 0. The row is first turned into its running sums,
// then each entry takes the sum `rise` places back, walking down so
// that every sum read is still unwritten. O(n m) for m the largest
// value, and no second row
package main

import "fmt"

const mod = 1000000007

var seed int64 = 3251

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
	dp := make([]int64, m+1)
	for j := int64(0); j <= m; j++ {
		if j <= nums[0] {
			dp[j] = 1
		}
	}
	for i := 1; i < len(nums); i++ {
		for j := int64(1); j <= m; j++ {
			dp[j] = (dp[j] + dp[j-1]) % mod
		}
		rise := nums[i] - nums[i-1]
		if rise < 0 {
			rise = 0
		}
		for j := m; j >= 0; j-- {
			if j > nums[i] || j < rise {
				dp[j] = 0
			} else {
				dp[j] = dp[j-rise]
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
	// 16 arrays of 2000 values from 1 to 1000, the constraints' most,
	// each starting at 1000 and falling by one at random about every 3
	// steps, never below 1, so that no count is 0; all drawn before any
	// is counted
	arrays := make([][]int64, 16)
	for a := range arrays {
		nums := []int64{1000}
		for len(nums) < 2000 {
			v := nums[len(nums)-1]
			if nextRandom()%3 == 0 {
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
	fmt.Printf("16 arrays of 2000 values: ways sum %d, checksum %d\n", total, check)
}
