// LeetCode #2904: Shortest and Lexicographically Smallest Beautiful
// String -- the bench's Go mirror (see ../beautiful.kara). Each span is
// copied through a byte slice, as Go's substrings would otherwise share.
package main

import "fmt"

var seed int64 = 2904

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func shortestBeautifulSubstring(s string, k int) string {
	ones := []int{}
	for i := 0; i < len(s); i++ {
		if s[i] == '1' {
			ones = append(ones, i)
		}
	}
	best := ""
	for i := 0; i+k <= len(ones); i++ {
		span := string([]byte(s[ones[i] : ones[i+k-1]+1]))
		if len(best) == 0 || len(span) < len(best) || (len(span) == len(best) && span < best) {
			best = span
		}
	}
	return best
}

func main() {
	const count, rounds, n = 100000, 10, 100
	type kase struct {
		s string
		k int
	}
	cases := make([]kase, 0, count)
	for c := 0; c < count; c++ {
		chance := nextRandom()%100 + 1
		b := make([]byte, n)
		for i := range b {
			if nextRandom()%100 < chance {
				b[i] = '1'
			} else {
				b[i] = '0'
			}
		}
		k := int(nextRandom()%20 + 1)
		cases = append(cases, kase{string(b), k})
	}
	var total, check int64
	for round := int64(0); round < rounds; round++ {
		for _, c := range cases {
			got := shortestBeautifulSubstring(c.s, c.k)
			total += int64(len(got))
			check = (check*31 + int64(len(got)) + round) % 1000000007
		}
	}
	fmt.Printf("%d strings of %d, %d rounds: lengths total %d, checksum %d\n", count, n, rounds, total, check)
}
