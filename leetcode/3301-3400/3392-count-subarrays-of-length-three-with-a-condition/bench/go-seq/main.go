// LeetCode #3392 bench -- mirrors three.kara: every run of three values,
// kept when twice the sum of the first and third equals the middle one.
package main

import "fmt"

func countSubarrays(nums []int64) int64 {
	var count int64
	for i := 0; i+2 < len(nums); i++ {
		if 2*(nums[i]+nums[i+2]) == nums[i+1] {
			count++
		}
	}
	return count
}

// ---- the bench --------------------------------------------------------

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 100 values, the constraints' most, from -4 to 4 so that triples
	// count often, drawn once; then 800000 rounds, the r-th setting one
	// value afresh and answering
	seed := int64(3392)
	n := int64(100)
	nums := make([]int64, n)
	for k := int64(0); k < n; k++ {
		nums[k] = nextRandom(&seed)%9 - 4
	}
	var total, check int64
	for r := int64(0); r < 800000; r++ {
		nums[r*7919%n] = nextRandom(&seed)%9 - 4
		got := countSubarrays(nums)
		total += got
		check = (check*31 + got) % 1000000007
	}
	fmt.Printf("800000 rounds over 100 values: sum %d, checksum %d\n", total, check)
}
