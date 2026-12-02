// LeetCode #1957 bench: ten strings of 10^5 letters built once, five of
// all 26 letters in runs of 1 to 6 and five of two letters at random, then
// 1000 calls of the ★ arm, each on the string the checksum so far picks,
// its answer folded by its length and its middle letter.

package main

import (
	"fmt"
	"strings"
)

// a character is kept unless the last two kept are both the same as it
func makeFancyString(s string) string {
	var out strings.Builder
	last := ' '
	run := 0
	for _, c := range s {
		if c == last {
			run++
		} else {
			last = c
			run = 1
		}
		if run <= 2 {
			out.WriteRune(c)
		}
	}
	return out.String()
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(1957)
	strs := make([]string, 0, 10)
	for k := 0; k < 10; k++ {
		var s strings.Builder
		for s.Len() < 100000 {
			if k%2 == 0 {
				c := byte('a' + nextRandom(&seed)%26)
				run := 1 + nextRandom(&seed)%6
				for r := int64(0); r < run; r++ {
					if s.Len() < 100000 {
						s.WriteByte(c)
					}
				}
			} else {
				s.WriteByte(byte('a' + nextRandom(&seed)%2))
			}
		}
		strs = append(strs, s.String())
	}
	check := int64(0)
	for c := 0; c < 1000; c++ {
		out := makeFancyString(strs[check%10])
		mid := int64(out[len(out)/2])
		check = (check*31 + int64(len(out))*131 + mid) % 1000000007
	}
	fmt.Printf("1000 calls: checksum %d\n", check)
}
