// Bench for LeetCode #3669: the star arm on
// 5000 cases generated in the loop. The LCG
// seeded 3669 -- state = (state * 1103515245
// + 12345) % 2147483648 -- continues across
// cases, and each case is n = 60000 + state
// % 40001 (so n spans 60000..100000, the top
// of the constraint range) with k = 5, after
// one LCG step. Each case is split into 5
// positive factors minimizing max - min by
// the star arm's non-decreasing divisor
// search, and every output element x folds
// into the sink as check = (check * 131 + x)
// % 1000000007. Generation is inside the
// timed region for every implementation.
// Prints "5000 cases: checksum N".
//

package main

import "fmt"

func powLe(d, slots, rem int64) bool {
	acc := int64(1)
	for i := int64(0); i < slots; i++ {
		if acc > rem/d {
			return false
		}
		acc *= d
	}
	return acc <= rem
}

var best [5]int64
var bestRange int64
var cur [5]int64
var depth int64

func search(rem, slots, start int64) {
	if slots == 1 {
		if rem >= start {
			cur[depth] = rem
			r := rem - cur[0]
			if r < bestRange {
				bestRange = r
				for i := int64(0); i <= depth; i++ {
					best[i] = cur[i]
				}
			}
		}
		return
	}
	for d := start; powLe(d, slots, rem); d++ {
		if rem%d == 0 {
			cur[depth] = d
			depth++
			search(rem/d, slots-1, d)
			depth--
		}
	}
}

func main() {
	state := int64(3669)
	var check int64
	for c := 0; c < 5000; c++ {
		state = (state*1103515245 +
			12345) % 2147483648
		n := 60000 + state%40001
		bestRange = n
		depth = 0
		search(n, 5, 1)
		for i := 0; i < 5; i++ {
			check = (check*131 + best[i]) %
				1000000007
		}
	}
	fmt.Printf("5000 cases: checksum %d\n",
		check)
}
