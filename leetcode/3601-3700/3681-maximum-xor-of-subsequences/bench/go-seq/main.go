// Bench for LeetCode #3681: the star arm on
// 20 cases generated in the loop. Each case
// is 100000 elements -- the length ceiling
// -- drawn by the LCG seeded 3681, state =
// (state * 1103515245 + 12345) % 2147483648,
// continuing across cases, one step per
// element giving value ((state / 65536) *
// 1103515245) % 1000000001, so values span
// the full range up to the 10^9 ceiling.
// Each case runs the full star arm, the
// leading-bit basis insertion and the
// descending greedy pass; with 100000
// full-range values the basis saturates at
// full rank and every case answers
// 1073741823 = 2^30 - 1, so the timed work
// is the insertion throughput at the
// ceiling. Generation is inside the timed
// region for every implementation. The sink
// folds every answer as check = (check *
// 131 + ans) % 1000000007 and prints "20
// cases: checksum N".

package main

import (
	"fmt"
	"math/bits"
)

func maxXorSubsequences(nums []int64) int64 {
	var basis [31]int64
	for _, v := range nums {
		x := v
		for x > 0 {
			b := bits.Len64(uint64(x)) - 1
			if basis[b] == 0 {
				basis[b] = x
				break
			}
			x ^= basis[b]
		}
	}
	var ans int64
	for b := 30; b >= 0; b-- {
		if cand := ans ^ basis[b]; cand > ans {
			ans = cand
		}
	}
	return ans
}

func main() {
	state := int64(3681)
	var check int64
	for c := 0; c < 20; c++ {
		nums := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			state = (state*1103515245 +
				12345) % 2147483648
			nums = append(nums,
				((state/65536)*1103515245)%
					1000000001)
		}
		ans := maxXorSubsequences(nums)
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
