// LeetCode #3524 bench -- Go: the star
// arm (remainder DP over subarrays
// ending at the current position) on
// 100 arrays of length 100000 (the
// constraint maximum) with k = 5 and
// values in 1..=20 from the LCG (seed
// 3524). Generation is inside the timed
// region. The checksum folds in each
// array's answer entries, in remainder
// order.
package main

import "fmt"

func findXValue(nums []int64, k int64) []int64 {
	dp := make([]int64, k)
	ndp := make([]int64, k)
	result := make([]int64, k)
	for _, x := range nums {
		v := x % k
		for r := int64(0); r < k; r++ {
			ndp[r] = 0
		}
		ndp[v]++
		for r := int64(0); r < k; r++ {
			ndp[(r*v)%k] += dp[r]
		}
		for r := int64(0); r < k; r++ {
			result[r] += ndp[r]
		}
		dp, ndp = ndp, dp
	}
	return result
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3524
	var check int64
	for c := 0; c < 100; c++ {
		nums := make([]int64, 100000)
		for i := range nums {
			nums[i] = 1 + nextRandom(&seed)%20
		}
		ans := findXValue(nums, 5)
		for _, x := range ans {
			check = (check*131 + x) % 1000000007
		}
	}
	fmt.Printf("100 arrays: checksum %d\n", check)
}
