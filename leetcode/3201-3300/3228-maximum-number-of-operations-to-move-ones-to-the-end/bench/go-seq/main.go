// LeetCode #3228 -- to take the most operations, move the leftmost
// movable 1 first, so every 1 stops at each block of 0s on its way to
// the end: a 1 costs one operation per block of 0s to its right. Read
// left to right, each block of 0s that starts just after a 1 is crossed
// by every 1 seen so far. O(n)
package main

import (
	"fmt"
	"strings"
)

func maxOperations(s string) int64 {
	var ones, total int64
	previous := '0'
	for _, c := range s {
		if c == '1' {
			ones++
		} else if previous == '1' {
			total += ones
		}
		previous = c
	}
	return total
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(3228)
	strs := make([]string, 0, 20)
	for r := 0; r < 20; r++ {
		oneIn := 2 + nextRandom(&seed)%5
		var b strings.Builder
		for i := 0; i < 100000; i++ {
			if nextRandom(&seed)%oneIn == 0 {
				b.WriteByte('1')
			} else {
				b.WriteByte('0')
			}
		}
		strs = append(strs, b.String())
	}
	var total, check int64
	for round := 0; round < 40; round++ {
		for _, s := range strs {
			moves := maxOperations(s)
			total += moves
			check = (check*31 + moves) % 1000000007
		}
	}
	fmt.Printf("20 strings of 100000 digits, 40 rounds: operation sum %d, checksum %d\n", total, check)
}
