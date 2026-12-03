// LeetCode #3264 -- the operations as stated: k times, scan for the
// smallest value, the first one on a tie, and multiply it. O(n k)

package main

import "fmt"

func getFinalState(nums []int64, k int, multiplier int64) []int64 {
	state := append([]int64(nil), nums...)
	for step := 0; step < k; step++ {
		smallest := 0
		for i := 1; i < len(state); i++ {
			if state[i] < state[smallest] {
				smallest = i
			}
		}
		state[smallest] *= multiplier
	}
	return state
}

var seed int64 = 3264

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	// 80000 arrays of 100 values from 1 to 100, the constraints' most,
	// each with k = 10 and a multiplier from 1 to 5, all drawn before any
	// is answered
	type benchCase struct {
		nums       []int64
		multiplier int64
	}
	cases := make([]benchCase, 0, 80000)
	for c := 0; c < 80000; c++ {
		nums := make([]int64, 0, 100)
		for i := 0; i < 100; i++ {
			nums = append(nums, 1+nextRandom()%100)
		}
		cases = append(cases, benchCase{nums, 1 + nextRandom()%5})
	}
	total, check := int64(0), int64(0)
	for _, bc := range cases {
		for _, x := range getFinalState(bc.nums, 10, bc.multiplier) {
			total += x
			check = (check*31 + x) % 1000000007
		}
	}
	fmt.Printf("80000 arrays of 100 values, k = 10: value sum %d, checksum %d\n", total, check)
}
