// LeetCode #2914: Minimum Number of Changes to Make Binary String
// Beautiful -- the bench's Go mirror (see ../beautiful.kara).
package main

import "fmt"

var seed int64 = 2914

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func minChanges(s string) int64 {
	var changes int64
	for i := 0; i < len(s); i += 2 {
		if s[i] != s[i+1] {
			changes++
		}
	}
	return changes
}

func main() {
	const count, rounds, n = 400, 10, 100000
	cases := make([]string, 0, count)
	for c := 0; c < count; c++ {
		mean := 1 + nextRandom()%20
		bit := nextRandom() % 2
		b := make([]byte, n)
		for i := range b {
			if nextRandom()%mean == 0 {
				bit = 1 - bit
			}
			if bit == 0 {
				b[i] = '0'
			} else {
				b[i] = '1'
			}
		}
		cases = append(cases, string(b))
	}
	var total, check int64
	for round := int64(0); round < rounds; round++ {
		for _, s := range cases {
			changes := minChanges(s)
			total += changes
			check = (check*31 + changes + round) % 1000000007
		}
	}
	fmt.Printf("%d strings of %d, %d rounds: changes total %d, checksum %d\n", count, n, rounds, total, check)
}
