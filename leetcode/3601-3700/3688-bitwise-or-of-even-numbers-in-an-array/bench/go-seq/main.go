// Bench for LeetCode #3688: the star arm on
// 20000 cases generated in the loop. The LCG
// seeded 3688 -- state = (state * 1103515245 +
// 12345) % 2147483648 -- continues across
// cases, and each case is 100 elements (the
// constraint ceiling), each element state % 100
// + 1 after one LCG step, so values span 1..100.
// Each case ORs its even elements together
// (filter, then fold from 0) and the answer x
// folds into the sink as check = (check * 131 +
// x) % 1000000007. Generation is inside the
// timed region for every implementation. Prints
// "20000 cases: checksum N".
//

package main

import "fmt"

func main() {
	state := int64(3688)
	var check int64
	for c := 0; c < 20000; c++ {
		nums := make([]int64, 0, 100)
		for i := 0; i < 100; i++ {
			state = (state*1103515245 +
				12345) % 2147483648
			nums = append(nums,
				state%100+1)
		}
		var ans int64
		for _, x := range nums {
			if x%2 == 0 {
				ans |= x
			}
		}
		check = (check*131 + ans) %
			1000000007
	}
	fmt.Printf("20000 cases: checksum %d\n",
		check)
}
