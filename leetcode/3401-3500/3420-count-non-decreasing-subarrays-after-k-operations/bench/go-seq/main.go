// LeetCode #3420 bench -- Go: the star arm
// (right-to-left sliding window over monotonic
// blocks) on 20 arrays from the LCG, each 100000
// long (the constraint maximum) with values in
// 0..999 and k = 5000. The checksum folds in each
// answer. Generation is inside the timed region.
// The block deque is a pair of slices with head
// and tail cursors: prepending consumes a slot
// below head, merging and shrinking move the
// cursors inward, so n slots always suffice.
package main

import "fmt"

func countNonDecreasingSubarraysAfterKOperations(nums []int64, k int64) int64 {
	if len(nums) == 0 {
		return 0
	}
	n := int64(len(nums))
	values := make([]int64, n)
	counts := make([]int64, n)
	head := n
	tail := n
	var cost int64
	r := n - 1
	var ans int64
	for l := n - 1; l >= 0; l-- {
		x := nums[l]
		merged := int64(1)
		for head < tail && values[head] <= x {
			cost += (x - values[head]) * counts[head]
			merged += counts[head]
			head++
		}
		head--
		values[head] = x
		counts[head] = merged
		for cost > k && r >= l {
			cost -= values[tail-1] - nums[r]
			counts[tail-1]--
			if counts[tail-1] == 0 {
				tail--
			}
			r--
		}
		if r >= l {
			ans += r - l + 1
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3420
	var check int64
	for q := 0; q < 20; q++ {
		nums := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			nums = append(nums, nextRandom(&seed)%1000)
		}
		got := countNonDecreasingSubarraysAfterKOperations(nums, 5000)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("20 queries: checksum %d\n", check)
}
