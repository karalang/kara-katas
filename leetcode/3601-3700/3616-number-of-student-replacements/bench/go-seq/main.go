// Bench for LeetCode #3616: the
// star arm on 50 queries, each an
// array of 100000 ranks generated
// in the loop from the LCG seeded
// 3616 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536 --
// continuing across queries, each
// rank drawn as draw % 100000 + 1.
// Generation is inside the timed
// region for every implementation.
// The sink folds every answer as
// check = (check * 131 + ans + 1) %
// 1000000007 and prints "50 cases:
// checksum N".

package main

import "fmt"

func totalReplacements(ranks []int64) int64 {
	if len(ranks) == 0 {
		return 0
	}
	best := ranks[0]
	var ans int64
	for _, x := range ranks[1:] {
		if x < best {
			best = x
			ans++
		}
	}
	return ans
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	var state int64 = 3616
	var check int64
	for q := 0; q < 50; q++ {
		ranks := make([]int64, 100000)
		for i := range ranks {
			ranks[i] =
				nextRandom(&state)%100000 + 1
		}
		check = (check*131 +
			totalReplacements(ranks) + 1) %
			1000000007
	}
	fmt.Printf("50 cases: checksum %d\n",
		check)
}
