// LeetCode #3396 bench -- Go: the star arm (scan from
// the right with a set of seen values; the first repeat met,
// at index i, gives i / 3 + 1 operations) on 10000 random
// arrays from the LCG: 1000..1500 values in 0..32767, so the
// first repeat from the right turns up after a few hundred
// inserts and most of each array is never scanned. The
// checksum folds in each answer. 
package main

import "fmt"

func minimumOperations(nums []int64) int64 {
	seen := make(map[int64]bool)
	for i := len(nums) - 1; i >= 0; i-- {
		if seen[nums[i]] {
			return int64(i/3 + 1)
		}
		seen[nums[i]] = true
	}
	return 0
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3396
	var check int64
	for c := 0; c < 10000; c++ {
		n := 1000 + nextRandom(&seed)%501
		nums := make([]int64, 0, n)
		for v := int64(0); v < n; v++ {
			nums = append(nums, nextRandom(&seed))
		}
		check = (check*131 + minimumOperations(nums)) % 1000000007
	}
	fmt.Printf("10000 random cases: checksum %d\n", check)
}
