// Bench for LeetCode #3578: the star arm on
// 40 cases of n = 50000 with k = 50,
// generated in the loop from the LCG (seed
// 3578, continuing across cases): each
// value is 1 + draw % 100, so values lie in
// 1..100 and the sliding window stays wide
// against k = 50. Generation is inside the
// timed region for every implementation.
// The sink folds every answer as check =
// (check * 131 + got % 1000000007) %
// 1000000007 and prints "40 cases: checksum
// N".

package main

import "fmt"

func countPartitions(nums []int64, k int64) int64 {
	n := len(nums)
	pref := make([]int64, 1, n+1)
	pref[0] = 1
	minq := make([]int64, n)
	maxq := make([]int64, n)
	minHead, minTail := 0, 0
	maxHead, maxTail := 0, 0
	left := 0
	var dp int64
	for i := 0; i < n; i++ {
		for minTail > minHead &&
			nums[minq[minTail-1]] >= nums[i] {
			minTail--
		}
		minq[minTail] = int64(i)
		minTail++
		for maxTail > maxHead &&
			nums[maxq[maxTail-1]] <= nums[i] {
			maxTail--
		}
		maxq[maxTail] = int64(i)
		maxTail++
		for nums[maxq[maxHead]]-
			nums[minq[minHead]] > k {
			if minq[minHead] == int64(left) {
				minHead++
			}
			if maxq[maxHead] == int64(left) {
				maxHead++
			}
			left++
		}
		dp = pref[i]
		if left > 0 {
			dp -= pref[left-1]
		}
		dp %= 1000000007
		if dp < 0 {
			dp += 1000000007
		}
		pref = append(pref,
			(pref[i]+dp)%1000000007)
	}
	return dp
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(3578)
	var check int64
	for c := 0; c < 40; c++ {
		nums := make([]int64, 0, 50000)
		for i := 0; i < 50000; i++ {
			nums = append(nums,
				1+nextRandom(&seed)%100)
		}
		got := countPartitions(nums, 50)
		check = (check*131 + got%1000000007) % 1000000007
	}
	fmt.Printf("40 cases: checksum %d\n", check)
}
