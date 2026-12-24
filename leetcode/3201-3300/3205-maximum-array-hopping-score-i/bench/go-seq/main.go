// LeetCode #3205 bench -- Go: the star arm (suffix-maximum
// greedy: one right-to-left pass accumulating the running
// maximum of nums[1..]) on 10000 random arrays from the LCG:
// 800..1200 values in 1..100000. The checksum folds in each
// array's score. Generation is inside the timed region, as in
// every mirror.
package main

import "fmt"

func maximumArrayHoppingScoreI(nums []int64) int64 {
	var best int64
	var total int64
	for i := len(nums) - 1; i >= 1; i-- {
		if nums[i] > best {
			best = nums[i]
		}
		total += best
	}
	return total
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3205
	var check int64
	for c := 0; c < 10000; c++ {
		n := 800 + nextRandom(&seed)%401
		nums := make([]int64, 0, n)
		for v := int64(0); v < n; v++ {
			nums = append(nums, 1+nextRandom(&seed)%100000)
		}
		check = (check*131 + maximumArrayHoppingScoreI(nums)) % 1000000007
	}
	fmt.Printf("10000 random cases: checksum %d\n", check)
}
