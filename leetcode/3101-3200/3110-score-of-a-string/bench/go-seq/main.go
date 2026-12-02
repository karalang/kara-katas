// LeetCode #3110 bench -- the ★ arm: the bytes beside their own tail,
// each pair's absolute difference summed.
package main

import (
	"fmt"
	"strings"
)

func scoreOfString(s string) int64 {
	score := int64(0)
	for i := 0; i+1 < len(s); i++ {
		d := int64(s[i]) - int64(s[i+1])
		if d < 0 {
			d = -d
		}
		score += d
	}
	return score
}

var seed int64 = 3110

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, n := 12, 1000000
	cases := make([]string, 0, count)
	for c := 0; c < count; c++ {
		var b strings.Builder
		for j := 0; j < n; j++ {
			b.WriteByte(byte('a' + nextRandom()%26))
		}
		cases = append(cases, b.String())
	}
	check := int64(0)
	for _, s := range cases {
		check = (check*31 + scoreOfString(s)) % 1000000007
	}
	fmt.Printf("%d strings of %d letters: checksum %d\n", count, n, check)
}
