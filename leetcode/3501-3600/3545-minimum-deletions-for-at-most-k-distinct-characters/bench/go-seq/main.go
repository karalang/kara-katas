// LeetCode #3545 bench -- Go: the
// star arm (26-slot frequency array,
// nonzero frequencies sorted, smallest
// distinct - k summed) on 30000
// strings of length 1000 generated in
// the loop from the LCG (seed 3545):
// each character advances seed =
// (seed * 1103515245 + 12345) %
// 2147483648 and takes the letter
// (seed / 65536) % 26; case i is asked
// k = 1 + i % 26, so every k from 1 to
// 26 is exercised. Generation is
// inside the timed region. The
// checksum folds in every answer as
// check = (check * 131 + got + 1) %
// 1000000007.
package main

import (
	"fmt"
	"sort"
)

func minDeletion(s []byte, k int64) int64 {
	var counts [26]int64
	for _, c := range s {
		counts[c-97]++
	}
	var freqs []int64
	for i := 0; i < 26; i++ {
		if counts[i] > 0 {
			freqs = append(freqs, counts[i])
		}
	}
	sort.Slice(freqs, func(i, j int) bool {
		return freqs[i] < freqs[j]
	})
	excess := int64(len(freqs)) - k
	if excess <= 0 {
		return 0
	}
	var ans int64
	for i := int64(0); i < excess; i++ {
		ans += freqs[i]
	}
	return ans
}

func main() {
	var seed int64 = 3545
	var check int64
	for c := int64(0); c < 30000; c++ {
		s := make([]byte, 0, 1000)
		for pos := 0; pos < 1000; pos++ {
			seed = (seed*1103515245 + 12345) % 2147483648
			pick := (seed / 65536) % 26
			s = append(s, byte(97+pick))
		}
		got := minDeletion(s, 1+c%26)
		check = (check*131 + got + 1) % 1000000007
	}
	fmt.Printf("30000 strings: checksum %d\n", check)
}
