// Bench for LeetCode #3719: the star
// arm on 40 cases generated in the
// loop, each 500 values in 1..100000
// from the LCG seeded 3719 (state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536),
// continuing across cases. The wide
// value range keeps almost every value
// distinct, so the distinct-even minus
// distinct-odd difference walks and
// the early stop cannot fire until
// late; generation is inside the timed
// region for every implementation. The
// sink folds each answer with
// fold(check, ans) = (check * 131 +
// ans) % 1000000007 and prints
// "40 cases: checksum N".
//
// Untested: no Go toolchain here.

package main

import "fmt"

func longestBalanced(nums []int64) int64 {
	n := int64(len(nums))
	var best int64 = 0
	for left := int64(0); left < n; left++ {
		if n-left <= best {
			break
		}
		seen := make(map[int64]bool)
		var diff int64 = 0
		for right := left; right < n; right++ {
			x := nums[right]
			if !seen[x] {
				seen[x] = true
				if x%2 == 0 {
					diff++
				} else {
					diff--
				}
			}
			if diff == 0 && right-left+1 > best {
				best = right - left + 1
			}
		}
	}
	return best
}

func main() {
	var seed int64 = 3719
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	var check int64 = 0
	for c := 0; c < 40; c++ {
		nums := make([]int64, 0, 500)
		for t := 0; t < 500; t++ {
			nums = append(nums, 1+next()%100000)
		}
		check = (check*131 + longestBalanced(nums)) % 1000000007
	}
	fmt.Printf("40 cases: checksum %d\n", check)
}
