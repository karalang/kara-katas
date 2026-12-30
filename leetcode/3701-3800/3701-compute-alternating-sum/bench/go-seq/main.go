// Bench for LeetCode #3701: the star arm on
// 5000 cases generated in the loop. The LCG
// seeded 3701 -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state / 65536 --
// continues across cases, and each case is
// 1000 values, each draw % 100 + 1, so uniform
// in 1..100; generation is inside the timed
// region for every implementation. Each case
// runs the star arm: enumerate pairs each
// value with its index, map signs it by the
// index's parity, and sum folds the signed
// values. The sink folds each answer with
// fold(check, ans + 100000), where fold(check,
// v) = (check * 131 + v) % 1000000007 -- the
// shift keeps every folded value positive,
// since no answer here is below -50000 -- and
// prints "5000 cases: checksum N".
//

package main

import "fmt"

func alternatingSum(nums []int64) int64 {
	var total int64
	for i, x := range nums {
		if i%2 == 0 {
			total += x
		} else {
			total -= x
		}
	}
	return total
}

func fold(check, val int64) int64 {
	return (check*131 + val) % 1000000007
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	state := int64(3701)
	var check int64
	for c := 0; c < 5000; c++ {
		nums := make([]int64, 0, 1000)
		for i := 0; i < 1000; i++ {
			nums = append(nums, nextRandom(&state)%100+1)
		}
		check = fold(check, alternatingSum(nums)+100000)
	}
	fmt.Printf("5000 cases: checksum %d\n", check)
}
