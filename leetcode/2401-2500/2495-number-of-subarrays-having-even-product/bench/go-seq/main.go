// LeetCode #2495 bench -- Go: the star arm (total subarrays
// minus the all-odd runs) on 100 random cases from the LCG:
// 1..32768 elements each, values 1..32768 (the LCG output
// range, shifted by one).
package main

import "fmt"

func evenProduct(nums []int64) int64 {
	n := int64(len(nums))
	var oddSubarrays int64
	var run int64
	for _, x := range nums {
		if x%2 != 0 {
			run++
		} else {
			oddSubarrays += run * (run + 1) / 2
			run = 0
		}
	}
	oddSubarrays += run * (run + 1) / 2
	return n*(n+1)/2 - oddSubarrays
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2495
	var check int64
	for c := 0; c < 100; c++ {
		n := 1 + nextRandom(&seed)%32768
		var nums []int64
		for i := int64(0); i < n; i++ {
			nums = append(nums, 1+nextRandom(&seed))
		}
		got := evenProduct(nums)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("100 random cases: checksum %d\n", check)
}
