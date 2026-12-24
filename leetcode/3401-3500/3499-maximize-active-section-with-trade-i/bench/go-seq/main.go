// LeetCode #3499 bench -- Go: the star arm
// (split the bytes on '1' for the zero-run
// lengths, the largest adjacent pair as the
// trade gain, plus the ones count) on 50 random
// strings of length 100000 (the constraint
// maximum) over the binary alphabet from the LCG
// (seed 3499). Generation is inside the timed
// region. The checksum folds in each answer.
package main

import (
	"bytes"
	"fmt"
)

func maxActiveSections(s []byte) int64 {
	var ones int64
	for _, ch := range s {
		if ch == '1' {
			ones++
		}
	}
	var zeros []int64
	for _, p := range bytes.Split(s, []byte{'1'}) {
		if len(p) > 0 {
			zeros = append(zeros, int64(len(p)))
		}
	}
	var best int64
	for i := 0; i+1 < len(zeros); i++ {
		if zeros[i]+zeros[i+1] > best {
			best = zeros[i] + zeros[i+1]
		}
	}
	return ones + best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3499
	var check int64
	for c := 0; c < 50; c++ {
		s := make([]byte, 100000)
		for i := range s {
			s[i] = byte('0' + nextRandom(&seed)%2)
		}
		check = (check*131 + maxActiveSections(s)) % 1000000007
	}
	fmt.Printf("50 random cases: checksum %d\n", check)
}
