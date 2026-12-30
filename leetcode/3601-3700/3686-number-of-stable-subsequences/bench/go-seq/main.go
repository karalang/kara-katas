// Bench for LeetCode #3686: the star arm on
// 200 cases generated in the loop. The LCG
// seeded 3686 -- state = (state * 1103515245 +
// 12345) % 2147483648 -- continues across
// cases, and each case is 5000 elements, each
// element state % 100000 + 1 after one LCG
// step, so values span the full 1..100000
// constraint range with both parities common.
// Each case counts its stable subsequences by
// the four-state DP over last parity and
// trailing run length, and every answer x
// folds into the sink as check = (check * 131
// + x) % 1000000007. Generation is inside the
// timed region for every implementation.
// Prints "200 cases: checksum N".
//

package main

import "fmt"

func stableSubsequences(nums []int64) int64 {
	var odd1, odd2, even1, even2 int64
	for _, x := range nums {
		if x%2 == 1 {
			add1 := (1 + even1 + even2) %
				1000000007
			add2 := odd1
			odd1 = (odd1 + add1) % 1000000007
			odd2 = (odd2 + add2) % 1000000007
		} else {
			add1 := (1 + odd1 + odd2) %
				1000000007
			add2 := even1
			even1 = (even1 + add1) %
				1000000007
			even2 = (even2 + add2) %
				1000000007
		}
	}
	return (odd1 + odd2 + even1 + even2) %
		1000000007
}

func main() {
	state := int64(3686)
	var check int64
	for c := 0; c < 200; c++ {
		nums := make([]int64, 0, 5000)
		for i := 0; i < 5000; i++ {
			state = (state*1103515245 +
				12345) % 2147483648
			nums = append(nums,
				state%100000+1)
		}
		check = (check*131 +
			stableSubsequences(nums)) %
			1000000007
	}
	fmt.Printf("200 cases: checksum %d\n",
		check)
}
