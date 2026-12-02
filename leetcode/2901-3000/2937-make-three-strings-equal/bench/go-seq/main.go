// LeetCode #2937 bench -- mirror of ops.kara: the longest common prefix
// walked letter by letter.
package main

import (
	"fmt"
	"strings"
)

func findMinimumOperations(s1, s2, s3 string) int64 {
	shortest := min(len(s1), len(s2), len(s3))
	common := 0
	for common < shortest && s1[common] == s2[common] && s2[common] == s3[common] {
		common++
	}
	if common == 0 {
		return -1
	}
	return int64(len(s1) + len(s2) + len(s3) - 3*common)
}

var seed int64 = 2937

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func randomLetters(n int64) string {
	var b strings.Builder
	for i := int64(0); i < n; i++ {
		if nextRandom()%2 == 0 {
			b.WriteByte('a')
		} else {
			b.WriteByte('b')
		}
	}
	return b.String()
}

func main() {
	count, rounds := 20000, 100
	cases := make([][3]string, 0, count)
	for c := 0; c < count; c++ {
		var lengths [3]int64
		for i := range lengths {
			lengths[i] = 1 + nextRandom()%100
		}
		shortest := min(lengths[0], lengths[1], lengths[2])
		shared := max(shortest-nextRandom()%3, 0)
		prefix := randomLetters(shared)
		var t [3]string
		for i, n := range lengths {
			t[i] = prefix + randomLetters(n-shared)
		}
		cases = append(cases, t)
	}
	var check int64
	for round := 0; round < rounds; round++ {
		for _, s := range cases {
			check = (check*31 + findMinimumOperations(s[0], s[1], s[2]) + 1 + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d triples, %d rounds: checksum %d\n", count, rounds, check)
}
