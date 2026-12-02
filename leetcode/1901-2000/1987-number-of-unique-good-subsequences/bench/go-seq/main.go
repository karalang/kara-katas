// LeetCode #1987 bench: ten strings of 10^5 binary digits, a 1 with
// chance 1 to 7 in 8, drawn once; then 500 calls of the ★ arm, each on
// the string the checksum so far picks.

package main

import (
	"fmt"
	"strings"
)

const MOD = 1000000007

func numberOfUniqueGoodSubsequences(binary string) int64 {
	// the distinct good subsequences, those that start with a 1, counted
	// by their last digit: a 1 extends every one of them and starts the
	// lone "1", which makes all that end in 1 now, as each that ended in 1
	// before is one of those extended; a 0 does the same for those that
	// end in 0, and starts nothing. "0" itself is counted apart, once if
	// any 0 is in the string
	var ends0, ends1, hasZero int64
	for i := 0; i < len(binary); i++ {
		if binary[i] == '1' {
			ends1 = (ends0 + ends1 + 1) % MOD
		} else {
			ends0 = (ends0 + ends1) % MOD
			hasZero = 1
		}
	}
	return (ends0 + ends1 + hasZero) % MOD
}

var seed int64 = 1987

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	strs := []string{}
	for s := 0; s < 10; s++ {
		ones := 1 + nextRandom()%7
		var b strings.Builder
		for i := 0; i < 100000; i++ {
			if nextRandom()%8 < ones {
				b.WriteByte('1')
			} else {
				b.WriteByte('0')
			}
		}
		strs = append(strs, b.String())
	}
	var check int64
	for c := 0; c < 500; c++ {
		check = (check*31 + numberOfUniqueGoodSubsequences(strs[check%10])) % 1000000007
	}
	fmt.Printf("500 calls: checksum %d\n", check)
}
