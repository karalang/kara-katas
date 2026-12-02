// LeetCode #3076 bench -- the ★ arm: each word's substrings by length,
// shortest first, and at the first length where any is found in no
// other word, the smallest of those.
package main

import (
	"fmt"
	"strings"
)

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func shortestSubstrings(arr []string) []string {
	answer := make([]string, 0, len(arr))
	for i, word := range arr {
		found := ""
		for length := 1; length <= len(word); length++ {
			for start := 0; start+length <= len(word); start++ {
				piece := word[start : start+length]
				elsewhere := false
				for j, other := range arr {
					if j != i && strings.Contains(other, piece) {
						elsewhere = true
						break
					}
				}
				if !elsewhere && (found == "" || piece < found) {
					found = piece
				}
			}
			if found != "" {
				break
			}
		}
		answer = append(answer, found)
	}
	return answer
}

func main() {
	count, size, length, rounds := 100, 100, 20, 3
	letters := "abcd"
	seed := int64(3076)
	cases := make([][]string, count)
	for c := 0; c < count; c++ {
		for w := 0; w < size; w++ {
			b := make([]byte, length)
			for k := range b {
				b[k] = letters[nextRandom(&seed)%4]
			}
			cases[c] = append(cases[c], string(b))
		}
	}
	var check int64
	for round := 0; round < rounds; round++ {
		for _, arr := range cases {
			for _, answer := range shortestSubstrings(arr) {
				for k := 0; k < len(answer); k++ {
					check = (check*131 + int64(answer[k])) % 1000000007
				}
				check = (check*131 + 1 + int64(round)) % 1000000007
			}
		}
	}
	fmt.Printf("%d arrays of %d words of %d letters, %d rounds: checksum %d\n", count, size, length, rounds, check)
}
