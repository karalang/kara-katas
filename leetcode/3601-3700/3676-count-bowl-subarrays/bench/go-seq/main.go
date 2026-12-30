// Bench for LeetCode #3676: the star arm on 100
// cases generated in the loop. Each case is
// 100000 elements -- the length ceiling -- a
// distinct permutation built from the LCG seeded
// 3676, state = (state * 1103515245 + 12345) %
// 2147483648, one step per case giving an offset
// state % 100000, element i equal to (((i * 7919
// + offset) % 100000) + 1) * 10000: 7919 is
// coprime to 100000, so the residues are a
// permutation of 0..99999 and the values span
// 10000..1000000000, touching the value ceiling.
// Each case runs the full star arm, the
// decreasing-stack pass. Generation is inside
// the timed region for every implementation. The
// sink folds every answer as check = (check *
// 131 + ans) % 1000000007 and prints "100 cases:
// checksum N".
//

package main

import "fmt"

func bowlSubarrays(nums []int64) int64 {
	var stack []int64
	var ans int64
	for _, x := range nums {
		for len(stack) > 0 && stack[len(stack)-1] < x {
			stack = stack[:len(stack)-1]
			if len(stack) > 0 {
				ans++
			}
		}
		stack = append(stack, x)
	}
	return ans
}

func main() {
	state := int64(3676)
	var check int64
	for c := 0; c < 100; c++ {
		state = (state*1103515245 + 12345) % 2147483648
		offset := state % 100000
		nums := make([]int64, 0, 100000)
		for i := int64(0); i < 100000; i++ {
			nums = append(nums, (((i*7919+offset)%100000)+1)*10000)
		}
		ans := bowlSubarrays(nums)
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("100 cases: checksum %d\n", check)
}
