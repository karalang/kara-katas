// Bench for LeetCode #3689: the star arm on
// 500 cases generated in the loop. The LCG
// seeded 3689 -- state = (state * 1103515245 +
// 12345) % 2147483648 -- continues across
// cases, and each case is 5000 elements, each
// element state % 1000000001 after one LCG
// step, so values span 0..1000000000; one
// further LCG step gives k = 1 + state %
// 100000, spanning 1..100000. Each case
// answers k * (max - min) and the answer x
// folds into the sink as check = (check * 131 +
// x) % 1000000007. Generation is inside the
// timed region for every implementation. Prints
// "500 cases: checksum N".
//

package main

import "fmt"

func main() {
	state := int64(3689)
	var check int64
	for c := 0; c < 500; c++ {
		nums := make([]int64, 0, 5000)
		for i := 0; i < 5000; i++ {
			state = (state*1103515245 +
				12345) % 2147483648
			nums = append(nums,
				state%1000000001)
		}
		state = (state*1103515245 +
			12345) % 2147483648
		k := 1 + state%100000
		lo := nums[0]
		hi := nums[0]
		for _, x := range nums {
			if x < lo {
				lo = x
			}
			if x > hi {
				hi = x
			}
		}
		ans := k * (hi - lo)
		check = (check*131 + ans) %
			1000000007
	}
	fmt.Printf("500 cases: checksum %d\n",
		check)
}
