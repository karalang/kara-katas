// LeetCode #3035: Maximum Palindromes After Operations -- the bench twin
// of palindromes.kara: the pairs among all the letters counted once,
// then the words taken shortest first, each needing half its length in
// pairs, while the pairs last.
package main

import (
	"fmt"
	"sort"
)

func maxPalindromesAfterOperations(words []string) int64 {
	var counts [26]int64
	for _, w := range words {
		for i := 0; i < len(w); i++ {
			counts[w[i]-'a']++
		}
	}
	var pairs int64
	for _, c := range counts {
		pairs += c / 2
	}
	lengths := make([]int64, len(words))
	for i, w := range words {
		lengths[i] = int64(len(w))
	}
	sort.Slice(lengths, func(a, b int) bool { return lengths[a] < lengths[b] })
	var answer int64
	for _, l := range lengths {
		if pairs < l/2 {
			break
		}
		pairs -= l / 2
		answer++
	}
	return answer
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, size, rounds = 1000, 100, int64(50)
	const alphabet = "abcdefghijklmnopqrstuvwxyz"
	seed := int64(3035)
	cases := make([][]string, count)
	for c := range cases {
		letters := []int64{2, 26}[nextRandom(&seed)%2]
		words := make([]string, size)
		for i := range words {
			l := 1 + nextRandom(&seed)%100
			b := make([]byte, l)
			for j := range b {
				b[j] = alphabet[nextRandom(&seed)%letters]
			}
			words[i] = string(b)
		}
		cases[c] = words
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, words := range cases {
			check = (check*31 + maxPalindromesAfterOperations(words) + round) % 1000000007
		}
	}
	fmt.Printf("%d lists of %d words, %d rounds: checksum %d\n", count, size, rounds, check)
}
