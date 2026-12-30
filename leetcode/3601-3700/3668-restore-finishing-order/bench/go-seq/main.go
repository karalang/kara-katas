// Bench for LeetCode #3668: the star arm
// on 20000 cases generated in the loop.
// The LCG seeded 3668 -- state = (state *
// 1103515245 + 12345) % 2147483648 --
// steps once per case and continues
// across cases. Each case is a race of
// 100 participants (the constraint
// ceiling): the finishing order is
// order[i] = (i * 37 + offset) % 100 + 1
// with offset = state % 100 (37 is
// coprime to 100, so this is a
// permutation of 1..100), and the eight
// friends (the friends ceiling) are
// start, start + 11, ..., start + 77
// with start = 1 + (state / 100) % 20,
// strictly increasing as required. The
// star arm collects the friends into a
// set and filters the finishing order
// down to its members; every output
// element x folds into the sink as
// check = (check * 131 + x) %
// 1000000007. Generation is inside the
// timed region for every implementation.
// Prints "20000 cases: checksum N".
//

package main

import "fmt"

func main() {
	state := int64(3668)
	var check int64
	for c := 0; c < 20000; c++ {
		state = (state*1103515245 +
			12345) % 2147483648
		offset := state % 100
		start := 1 + (state/100)%20
		order := make([]int64, 0, 100)
		for i := int64(0); i < 100; i++ {
			order = append(order,
				(i*37+offset)%100+1)
		}
		friendSet := make(map[int64]bool, 8)
		for k := int64(0); k < 8; k++ {
			friendSet[start+11*k] = true
		}
		for _, x := range order {
			if friendSet[x] {
				check = (check*131 + x) %
					1000000007
			}
		}
	}
	fmt.Printf("20000 cases: checksum %d\n",
		check)
}
