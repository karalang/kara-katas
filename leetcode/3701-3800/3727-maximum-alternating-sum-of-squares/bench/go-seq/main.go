// Bench for LeetCode #3727: the star
// arm on 1000 cases generated in the
// loop, each an array of length 1000
// with values (draw % 1601 - 800) * 50,
// so in -40000..40000 in steps of 50,
// from the LCG seeded 3727 (state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536),
// continuing across cases. Each case
// sorts its 1000 squares and splits
// them at the middle; generation is
// inside the timed region for every
// implementation. The sink folds each
// answer with fold(check, ans) =
// ((check * 131 + ans) % 1000000007 +
// 1000000007) % 1000000007 and prints
// "1000 cases: checksum N".
//
// Untested: no Go toolchain here.
//
package main

import (
	"fmt"
	"sort"
)

func maxAlternatingSum(nums []int64) int64 {
	sq := make([]int64, len(nums))
	for i, x := range nums {
		sq[i] = x * x
	}
	sort.Slice(sq, func(i, j int) bool {
		return sq[i] < sq[j]
	})
	var ans int64 = 0
	for i, s := range sq {
		if i < len(sq)/2 {
			ans -= s
		} else {
			ans += s
		}
	}
	return ans
}

func main() {
	var seed int64 = 3727
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	var check int64 = 0
	for c := 0; c < 1000; c++ {
		nums := make([]int64, 1000)
		for t := range nums {
			nums[t] = (next()%1601 - 800) * 50
		}
		check = ((check*131+maxAlternatingSum(nums))%1000000007 + 1000000007) % 1000000007
	}
	fmt.Printf("1000 cases: checksum %d\n", check)
}
