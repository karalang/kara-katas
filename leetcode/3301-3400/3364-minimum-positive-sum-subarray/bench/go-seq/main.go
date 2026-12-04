// LeetCode #3364 -- the bench in Go, the ★ arm: prefix sums, so every
// subarray's sum is one difference; each start tried with each length
// from l to r that fits, and the least sum above 0 kept.
package main

import "fmt"

func minimumSumSubarray(nums []int64, l, r int) int64 {
	n := len(nums)
	prefix := make([]int64, n+1)
	for i := 0; i < n; i++ {
		prefix[i+1] = prefix[i] + nums[i]
	}
	best := int64(-1)
	for i := 0; i < n; i++ {
		for length := l; length < r+1; length++ {
			if i+length > n {
				break
			}
			sum := prefix[i+length] - prefix[i]
			if sum > 0 && (best == -1 || sum < best) {
				best = sum
			}
		}
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 100 values from -1000 to 1000, the constraints' most, drawn once;
	// then 10000 rounds, the k-th setting one value and answering with l =
	// 1 + k % 20 and r = 100 - k % 30
	seed := int64(3364)
	const n = 100
	nums := make([]int64, n)
	for i := range nums {
		nums[i] = nextRandom(&seed)%2001 - 1000
	}
	var total, check int64
	for k := 0; k < 10000; k++ {
		nums[k*37%n] = int64(k*7919%2001) - 1000
		got := minimumSumSubarray(nums, 1+k%20, n-k%30)
		total += got
		check = (check*31 + got + 1) % 1000000007
	}
	fmt.Printf("10000 rounds over 100 values: sum %d, checksum %d\n", total, check)
}
