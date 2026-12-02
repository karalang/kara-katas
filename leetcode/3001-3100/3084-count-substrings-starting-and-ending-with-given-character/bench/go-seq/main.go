// LeetCode #3084 bench -- the ★ arm's mirror: count the places holding c,
// then m (m + 1) / 2.
package main

import "fmt"

func countSubstrings(s []byte, c byte) int64 {
	var m int64
	for _, x := range s {
		if x == c {
			m++
		}
	}
	return m * (m + 1) / 2
}

var seed int64 = 3084

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size, rounds := 20, 1000000, 3
	letters := []byte("abcde")
	cases := make([][]byte, count)
	for k := range cases {
		s := make([]byte, size)
		for j := range s {
			s[j] = letters[nextRandom()%5]
		}
		cases[k] = s
	}
	var check int64
	for round := 0; round < rounds; round++ {
		for i, s := range cases {
			check = (check*31 + countSubstrings(s, letters[(i+round)%5])%1000000007) % 1000000007
		}
	}
	fmt.Printf("%d strings of %d letters, %d rounds: checksum %d\n", count, size, rounds, check)
}
