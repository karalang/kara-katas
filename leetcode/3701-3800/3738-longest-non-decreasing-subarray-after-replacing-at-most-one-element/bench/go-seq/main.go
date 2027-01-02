// Bench for LeetCode #3738: the star arm on 3000
// cases generated in the loop, each 1024 values
// in 0..7 from the LCG seeded 3738 (state =
// (state * 1103515245 + 12345) % 2147483648, draw
// = state / 65536; one draw per value, value =
// draw % 8), continuing across cases. Each case
// builds prefix and suffix non-decreasing runs
// and tries every index as the replaced element;
// generation is inside the timed region for every
// implementation. The sink folds each answer with
// fold(check, ans) = ((check * 131 + ans) %
// 1000000007 + 1000000007) % 1000000007 and
// prints "3000 cases: checksum N". Untested: no Go
// toolchain here.

package main

import "fmt"

func longestNonDecreasingAfterReplacement(
	nums []int64) int64 {
	n := len(nums)
	if n == 0 {
		return 0
	}
	left := make([]int64, 0, n)
	for i := 0; i < n; i++ {
		if i > 0 && nums[i-1] <= nums[i] {
			left = append(left, left[i-1]+1)
		} else {
			left = append(left, 1)
		}
	}
	right := make([]int64, n)
	for i := range right {
		right[i] = 1
	}
	for i := n - 2; i >= 0; i-- {
		if nums[i] <= nums[i+1] {
			right[i] = right[i+1] + 1
		}
	}
	var best int64 = 1
	for i := 0; i < n; i++ {
		var l, r int64
		if i > 0 {
			l = left[i-1]
		}
		if i+1 < n {
			r = right[i+1]
		}
		var cand int64
		if i == 0 || i == n-1 ||
			nums[i-1] <= nums[i+1] {
			cand = l + 1 + r
		} else if l > r {
			cand = l + 1
		} else {
			cand = r + 1
		}
		if cand > best {
			best = cand
		}
	}
	return best
}

func main() {
	var seed int64 = 3738
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	var check int64
	for c := 0; c < 3000; c++ {
		nums := make([]int64, 0, 1024)
		for t := 0; t < 1024; t++ {
			nums = append(nums, next()%8)
		}
		check = ((check*131+
			longestNonDecreasingAfterReplacement(nums))%1000000007 +
			1000000007) % 1000000007
	}
	fmt.Printf("3000 cases: checksum %d\n", check)
}
