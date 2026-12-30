// Bench for LeetCode #3663: the star
// arm on 300000 cases generated in the
// loop. The LCG seeded 3663 -- state =
// (state * 1103515245 + 12345) %
// 2147483648 -- continues across cases,
// and each case takes n = 1 + state %
// 2147483647, so nearly every case is a
// full ten digits spread over the whole
// constraint range and every digit is
// peeled and counted before the ten
// slots are scanned; no case exits
// early. The work is the per-digit
// peel, the fixed ten-slot frequency
// count and the answer scan, on top of
// the same generation step every
// implementation runs. Generation is
// inside the timed region for every
// implementation. The sink folds every
// answer digit as check = (check * 131
// + answer) % 1000000007 and prints
// "300000 cases: checksum N".

package main

import "fmt"

func leastFrequentDigit(n int64) int64 {
	if n == 0 {
		return 0
	}
	counts := make([]int64, 10)
	x := n
	if n < 0 {
		x = -n
	}
	for x > 0 {
		counts[x%10]++
		x /= 10
	}
	var best int64
	bestCount := int64(11)
	for d := int64(0); d < 10; d++ {
		if counts[d] > 0 &&
			counts[d] < bestCount {
			best = d
			bestCount = counts[d]
		}
	}
	return best
}

func main() {
	state := int64(3663)
	var check int64
	for c := 0; c < 300000; c++ {
		state = (state*1103515245 + 12345) %
			2147483648
		n := 1 + state%2147483647
		ans := leastFrequentDigit(n)
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("300000 cases: checksum %d\n",
		check)
}
