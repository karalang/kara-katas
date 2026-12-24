// LeetCode #3487 bench -- Go: the star arm (one pass
// with a map as the set of positive values already
// counted, tracking the largest element for the
// no-positive case) on 100 random instances of
// n = 20000 values in -5000..5000 from the LCG (seed
// 3487). The value range is widened past the
// constraints (-100..100) so the set holds thousands
// of distinct positives instead of saturating at 100.
// Generation is inside the timed region. The checksum
// folds in each answer (+ 100, as in the harness).
package main

import "fmt"

func maxSum(nums []int64) int64 {
	seen := make(map[int64]bool)
	var total int64
	best := nums[0]
	for _, x := range nums {
		if x > best {
			best = x
		}
		if x > 0 && !seen[x] {
			seen[x] = true
			total += x
		}
	}
	if best <= 0 {
		return best
	}
	return total
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3487
	var check int64
	for c := 0; c < 100; c++ {
		nums := make([]int64, 0, 20000)
		for i := 0; i < 20000; i++ {
			nums = append(nums, nextRandom(&seed)%10001-5000)
		}
		check = (check*131 + maxSum(nums) + 100) % 1000000007
	}
	fmt.Printf("100 random cases: checksum %d\n", check)
}
