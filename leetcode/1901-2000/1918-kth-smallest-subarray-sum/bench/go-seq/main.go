// LeetCode #1918 bench -- Go: the star arm (binary search on the
// answer, sliding-window count) on 50 rounds of 20000 numbers of 1
// to 100 from the LCG, k = 200000.
package main

import "fmt"

func countLeq(nums []int64, limit int64) int64 {
	var left int64
	var sum int64
	var count int64
	for right := int64(0); right < int64(len(nums)); right++ {
		sum += nums[right]
		for sum > limit {
			sum -= nums[left]
			left++
		}
		count += right - left + 1
	}
	return count
}

func kthSmallestSubarraySum(nums []int64, k int64) int64 {
	lo := int64(1)
	var hi int64
	for _, x := range nums {
		hi += x
	}
	for lo < hi {
		mid := (lo + hi) / 2
		if countLeq(nums, mid) >= k {
			hi = mid
		} else {
			lo = mid + 1
		}
	}
	return lo
}

func main() {
	var seed int64 = 1918
	var check int64
	for round := 0; round < 50; round++ {
		nums := make([]int64, 20000)
		for i := range nums {
			seed = (seed*1103515245 + 12345) % 2147483648
			nums[i] = 1 + (seed/65536)%100
		}
		got := kthSmallestSubarraySum(nums, 200000)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("50 rounds of 20000 numbers, k=200000: checksum %d\n", check)
}
