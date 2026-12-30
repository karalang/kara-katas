// Bench for LeetCode #3702: the star arm on
// 20000 cases generated in the loop. The LCG
// seeded 3702 -- state = (state * 1103515245
// + 12345) % 2147483648, draw = state / 65536
// -- continues across cases, and each case
// builds an array of length 1000 with values
// draw * 30000 (below the 10^9 ceiling, since
// draw < 32768). Each case runs the star arm:
// fold the array to its total XOR, test for
// any non-zero element, answer 1000, 999 or
// 0; generation is inside the timed region
// for every implementation. The sink folds
// each answer with fold(check, ans), where
// fold(check, v) = (check * 131 + v) %
// 1000000007, and prints "20000 cases:
// checksum N".
//

package main

import "fmt"

func longestSubsequence(nums []int64) int64 {
	var total int64
	anyNonzero := false
	for _, x := range nums {
		total ^= x
		if x != 0 {
			anyNonzero = true
		}
	}
	if total != 0 {
		return int64(len(nums))
	}
	if anyNonzero {
		return int64(len(nums)) - 1
	}
	return 0
}

func fold(check, val int64) int64 {
	return (check*131 + val) % 1000000007
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	state := int64(3702)
	var check int64
	for c := 0; c < 20000; c++ {
		var nums []int64
		for i := 0; i < 1000; i++ {
			nums = append(nums,
				nextRandom(&state)*30000)
		}
		check = fold(check,
			longestSubsequence(nums))
	}
	fmt.Printf("20000 cases: checksum %d\n", check)
}
