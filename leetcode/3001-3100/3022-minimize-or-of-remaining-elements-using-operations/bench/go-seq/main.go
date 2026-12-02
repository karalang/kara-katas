// LeetCode #3022: Minimize OR of Remaining Elements Using Operations --
// the bench twin of least.kara: bit by bit from the top, a bit kept out
// of the answer when the runs that clear every bit kept out need at
// most k merges.
package main

import "fmt"

func minOrAfterOperations(nums []int64, k int64) int64 {
	var answer, out int64
	for bit := 29; bit >= 0; bit-- {
		trial := out | int64(1)<<bit
		var merges int64
		run := int64(-1)
		for _, x := range nums {
			run = run & x & trial
			if run != 0 {
				merges++
			} else {
				run = -1
			}
		}
		if merges > k {
			answer |= int64(1) << bit
		} else {
			out = trial
		}
	}
	return answer
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, n, rounds = 20, 100000, int64(5)
	seed := int64(3022)
	cases := make([][]int64, count)
	ks := make([]int64, count)
	for c := 0; c < count; c++ {
		cases[c] = make([]int64, n)
		for i := range cases[c] {
			hi := nextRandom(&seed)
			lo := nextRandom(&seed)
			cases[c][i] = (hi<<15 | lo) % (1 << 30)
		}
		ks[c] = nextRandom(&seed) % n
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := 0; c < count; c++ {
			check = (check*31 + minOrAfterOperations(cases[c], ks[c]) + round) % 1000000007
		}
	}
	fmt.Printf("%d arrays of %d values, %d rounds: checksum %d\n", count, n, rounds, check)
}
