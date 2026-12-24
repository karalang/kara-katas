// LeetCode #3409 bench -- Go: the star arm (DP by value
// and difference with a suffix maximum over the
// difference, dp[v][d] the longest valid subsequence
// ending at a seen v with last difference at least d,
// stored flat as dp[v*300+d]) on 8 queries from the
// LCG, each of length 10000 with values in 1..300, so
// every call sweeps 10000*300 difference states. The
// checksum folds in each answer.
package main

import "fmt"

func longestSubsequence(nums []int64) int64 {
	dp := make([]int64, 301*300)
	var ans int64
	for _, x := range nums {
		var suffix int64
		for d := int64(299); d >= 0; d-- {
			var best int64
			if x-d >= 1 && dp[(x-d)*300+d] > best {
				best = dp[(x-d)*300+d]
			}
			if x+d <= 300 && dp[(x+d)*300+d] > best {
				best = dp[(x+d)*300+d]
			}
			var cur int64
			if best > 0 {
				cur = best + 1
			}
			if cur > suffix {
				suffix = cur
			}
			val := suffix
			if val < 1 {
				val = 1
			}
			if val > dp[x*300+d] {
				dp[x*300+d] = val
			}
		}
		if suffix > ans {
			ans = suffix
		}
		if ans < 1 {
			ans = 1
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3409
	var check int64
	for q := 0; q < 8; q++ {
		nums := make([]int64, 10000)
		for i := range nums {
			nums[i] = 1 + nextRandom(&seed)%300
		}
		check = (check*131 + longestSubsequence(nums)) % 1000000007
	}
	fmt.Printf("8 queries: checksum %d\n", check)
}
