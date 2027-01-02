// Bench for LeetCode #3736: the star
// arm on 1000 cases generated in the
// loop, each an array of length 5000
// -- deliberately beyond the n <= 100
// constraint, for timing, since at
// constraint scale the closed form is
// too fast to measure -- with values
// uniform in 1..100 from the LCG
// seeded 3736 (state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536), continuing
// across cases. Each case runs the
// closed form max * n - sum;
// generation is inside the timed
// region for every implementation.
// The sink folds each answer with
// fold(check, ans) = ((check * 131 +
// ans) % 1000000007 + 1000000007) %
// 1000000007 and prints "1000 cases:
// checksum N".
// Untested: no Go toolchain here.
//
package main

import "fmt"

func minMoves(nums []int64) int64 {
	if len(nums) == 0 {
		return 0
	}
	mx := nums[0]
	var sum int64 = 0
	for _, x := range nums {
		if x > mx {
			mx = x
		}
		sum += x
	}
	return mx*int64(len(nums)) - sum
}

func main() {
	var seed int64 = 3736
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	var check int64 = 0
	for c := 0; c < 1000; c++ {
		nums := make([]int64, 0, 5000)
		for i := 0; i < 5000; i++ {
			nums = append(nums, 1+next()%100)
		}
		check = ((check*131+minMoves(nums))%1000000007 + 1000000007) % 1000000007
	}
	fmt.Printf("1000 cases: checksum %d\n", check)
}
