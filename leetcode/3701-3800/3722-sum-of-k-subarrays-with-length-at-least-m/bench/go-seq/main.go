// Bench for LeetCode #3722: the star
// arm on 300 cases generated in the
// loop, each 1000 values in -10..10,
// then m in 1..3 and k in 1..20, from
// the LCG seeded 3722 (state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536),
// continuing across cases. Each case
// runs the prefix-sum DP over segment
// count with a running best of
// prev[s] - prefix[s]; generation is
// inside the timed region for every
// implementation. The sink folds each
// answer with fold(check, ans) =
// ((check * 131 + ans) % 1000000007 +
// 1000000007) % 1000000007 and prints
// "300 cases: checksum N".
// Untested: no Go toolchain here.
//
package main

import "fmt"

func sumOfKSubarrays(nums []int64, k int64, m int64) int64 {
	n := len(nums)
	neg := int64(-400000000000000)
	prefix := make([]int64, n+1)
	for i := 0; i < n; i++ {
		prefix[i+1] = prefix[i] + nums[i]
	}
	prev := make([]int64, n+1)
	for t := int64(0); t < k; t++ {
		cur := make([]int64, n+1)
		for i := range cur {
			cur[i] = neg
		}
		best := neg
		for i := 0; i <= n; i++ {
			if int64(i) >= m {
				s := i - int(m)
				if prev[s] != neg {
					cand := prev[s] - prefix[s]
					if cand > best {
						best = cand
					}
				}
			}
			if i > 0 {
				cur[i] = cur[i-1]
			}
			if best != neg {
				cand := prefix[i] + best
				if cand > cur[i] {
					cur[i] = cand
				}
			}
		}
		prev = cur
	}
	return prev[n]
}

func main() {
	var seed int64 = 3722
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	var check int64 = 0
	for c := 0; c < 300; c++ {
		nums := make([]int64, 0, 1000)
		for t := 0; t < 1000; t++ {
			nums = append(nums, next()%21-10)
		}
		m := 1 + next()%3
		k := 1 + next()%20
		check = ((check*131+sumOfKSubarrays(nums, k, m))%1000000007 + 1000000007) % 1000000007
	}
	fmt.Printf("300 cases: checksum %d\n", check)
}
