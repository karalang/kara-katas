// LeetCode #3473 bench -- Go: the star arm (rolling
// DP over prefix sums, one layer per subarray, a
// running maximum of prev[p] - prefix[p]) on 10 random
// arrays of n = 20000 from the LCG, values in -10..10,
// scaled beyond the n <= 2000 constraint so the work
// is measurable, with k = 10 and m cycling 1, 2, 3 by
// case index. The checksum folds in each answer,
// negative answers folded back into range.
package main

import "fmt"

func maxSum(nums []int64, k int64, m int64) int64 {
	n := int64(len(nums))
	prefix := make([]int64, n+1)
	for i := int64(0); i < n; i++ {
		prefix[i+1] = prefix[i] + nums[i]
	}
	const neg int64 = -1000000000000000
	prev := make([]int64, n+1)
	for t := int64(1); t <= k; t++ {
		cur := make([]int64, n+1)
		for i := range cur {
			cur[i] = neg
		}
		best := neg
		for i := int64(0); i <= n; i++ {
			if i >= m && prev[i-m] > neg/2 && prev[i-m]-prefix[i-m] > best {
				best = prev[i-m] - prefix[i-m]
			}
			if best > neg/2 {
				cur[i] = prefix[i] + best
			}
			if i > 0 && cur[i-1] > cur[i] {
				cur[i] = cur[i-1]
			}
		}
		prev = cur
	}
	return prev[n]
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3473
	var check int64
	for c := int64(0); c < 10; c++ {
		nums := make([]int64, 0, 20000)
		for i := 0; i < 20000; i++ {
			nums = append(nums, nextRandom(&seed)%21-10)
		}
		got := maxSum(nums, 10, 1+c%3)
		check = ((check*131+got)%1000000007 + 1000000007) % 1000000007
	}
	fmt.Printf("10 random cases: checksum %d\n", check)
}
