// Bench for LeetCode #3685: the star arm on
// 64 cases generated in the loop. The LCG
// seeded 3685 -- state = (state * 1103515245
// + 12345) % 2147483648 -- continues across
// cases, and each case is 200 elements, each
// element state % 200 + 1 after one LCG step,
// so values span 1..200. Each case answers
// all 200 caps for k = 500 by sorting once
// and sweeping the cap upward with an
// incremental subset-sum table over the
// elements below the cap plus a residue check
// over the capped count, and every output
// entry folds into the sink as 1 for true and
// 0 for false, check = (check * 131 + x) %
// 1000000007. Generation is inside the timed
// region for every implementation. Prints "64
// cases: checksum N".
//

package main

import (
	"fmt"
	"sort"
)

func subsequenceCapping(nums []int64,
		k int64) []bool {
	n := int64(len(nums))
	vals := make([]int64, len(nums))
	copy(vals, nums)
	sort.Slice(vals, func(i, j int) bool {
		return vals[i] < vals[j]
	})
	dp := make([]bool, k+1)
	dp[0] = true
	out := make([]bool, 0, n)
	var p int64
	for x := int64(1); x <= n; x++ {
		for p < n && vals[p] < x {
			v := vals[p]
			if v >= 1 && v <= k {
				for s := k; s >= v; s-- {
					if dp[s-v] {
						dp[s] = true
					}
				}
			}
			p++
		}
		capped := n - p
		ans := false
		for t := int64(0); t <= capped &&
				t*x <= k; t++ {
			if dp[k-t*x] {
				ans = true
			}
		}
		out = append(out, ans)
	}
	return out
}

func main() {
	state := int64(3685)
	var check int64
	for c := 0; c < 64; c++ {
		nums := make([]int64, 0, 200)
		for i := 0; i < 200; i++ {
			state = (state*1103515245 +
				12345) % 2147483648
			nums = append(nums,
				state%200+1)
		}
		out := subsequenceCapping(nums, 500)
		for _, b := range out {
			var bit int64
			if b {
				bit = 1
			}
			check = (check*131 + bit) %
				1000000007
		}
	}
	fmt.Printf("64 cases: checksum %d\n",
		check)
}
