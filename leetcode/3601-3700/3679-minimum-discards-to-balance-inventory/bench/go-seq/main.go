// Bench for LeetCode #3679: the star arm on
// 20 cases generated in the loop. Each case
// is 100000 arrivals -- the length ceiling --
// drawn from about 100 types by the LCG
// seeded 3679, state = (state * 1103515245 +
// 12345) % 2147483648, continuing across
// cases, one step per arrival giving type 1 +
// (state / 65536) % 100, with w = 1000 and m
// = 5: a type expects about 10 arrivals per
// window against a cap of 5 kept, so over
// half of all arrivals are discarded and both
// the keep and discard paths run hot. Each
// case runs the full star arm, the sliding-
// window Map counts with kept flags.
// Generation is inside the timed region for
// every implementation. The sink folds every
// answer as check = (check * 131 + ans) %
// 1000000007 and prints "20 cases: checksum
// N".

package main

import "fmt"

func minArrivalsToDiscard(arrivals []int64,
	w, m int64) int64 {
	counts := make(map[int64]int64)
	kept := make([]bool, len(arrivals))
	var discards int64
	for i, x := range arrivals {
		if int64(i) >= w && kept[i-int(w)] {
			counts[arrivals[i-int(w)]]--
		}
		if counts[x] < m {
			kept[i] = true
			counts[x]++
		} else {
			discards++
		}
	}
	return discards
}

func main() {
	state := int64(3679)
	var check int64
	for c := 0; c < 20; c++ {
		arrivals := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			state = (state*1103515245 +
				12345) % 2147483648
			arrivals = append(arrivals,
				1+(state/65536)%100)
		}
		ans := minArrivalsToDiscard(
			arrivals, 1000, 5)
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
