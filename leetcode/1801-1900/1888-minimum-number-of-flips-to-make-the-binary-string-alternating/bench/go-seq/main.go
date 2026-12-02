// LeetCode #1888: Minimum Number of Flips to Make the Binary String
// Alternating -- the bench in Go: the same ★ algorithm and workload as
// min_flips.kara.
package main

import (
	"fmt"
	"strings"
)

func minFlips(s string) int64 {
	n := int64(len(s))
	best := n
	var diff int64
	for i := int64(0); i < 2*n; i++ {
		b := int64(s[i%n] - '0')
		if b != i%2 {
			diff++
		}
		if i >= n {
			o := int64(s[(i-n)%n] - '0')
			if o != (i-n)%2 {
				diff--
			}
		}
		if i >= n-1 {
			best = min(best, diff, n-diff)
		}
	}
	return best
}

var seed int64 = 1888

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	cases := make([]string, 20)
	for c := range cases {
		n := 100000 - c%2
		var sb strings.Builder
		for i := 0; i < n; i++ {
			if nextRandom()%2 == 0 {
				sb.WriteByte('0')
			} else {
				sb.WriteByte('1')
			}
		}
		cases[c] = sb.String()
	}
	var check int64
	for call := int64(0); call < 200; call++ {
		s := cases[(check*7+call)%20]
		check = (check*31 + minFlips(s)) % 1000000007
	}
	fmt.Printf("200 calls: checksum %d\n", check)
}
