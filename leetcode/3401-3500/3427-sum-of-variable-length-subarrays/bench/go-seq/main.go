// LeetCode #3427 bench -- Go: the star arm (prefix
// sums, each subarray a prefix difference; Go has no
// scan, so the prefix slice is an index loop) on 200
// arrays from the LCG, each 50000 values in 1..1000,
// far beyond the constraint box (n <= 100) so the
// scan is measurable. The checksum folds in each
// answer. Generation is inside the timed region.
package main

import "fmt"

func subarraySum(nums []int64) int64 {
	n := len(nums)
	prefix := make([]int64, n+1)
	for i, v := range nums {
		prefix[i+1] = prefix[i] + v
	}
	var ans int64
	for i, v := range nums {
		if v < 0 {
			continue
		}
		start := int64(i) - v
		if start < 0 {
			start = 0
		}
		ans += prefix[i+1] - prefix[start]
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3427
	var check int64
	for q := 0; q < 200; q++ {
		nums := make([]int64, 0, 50000)
		for v := 0; v < 50000; v++ {
			nums = append(nums, 1+nextRandom(&seed)%1000)
		}
		got := subarraySum(nums)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("200 queries: checksum %d\n", check)
}
