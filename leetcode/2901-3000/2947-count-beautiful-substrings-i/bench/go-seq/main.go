// LeetCode #2947: Count Beautiful Substrings I -- Go mirror of
// beautiful.kara (★): every start, the substring grown one letter at a
// time with its vowels and consonants counted as it goes.
package main

import "fmt"

func isVowel(c byte) bool {
	return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u'
}

func beautifulSubstrings(s string, k int64) int64 {
	n := len(s)
	var count int64
	for start := 0; start < n; start++ {
		var vowels, consonants int64
		for end := start; end < n; end++ {
			if isVowel(s[end]) {
				vowels++
			} else {
				consonants++
			}
			if vowels == consonants && vowels*consonants%k == 0 {
				count++
			}
		}
	}
	return count
}

var seed int64 = 2947

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 120, 3
	alphabet := "abecidofug"
	type kase struct {
		text string
		k    int64
	}
	cases := make([]kase, 0, count)
	for c := 0; c < count; c++ {
		b := make([]byte, 1000)
		for j := range b {
			b[j] = alphabet[nextRandom()%10]
		}
		k := 1 + nextRandom()%100
		cases = append(cases, kase{string(b), k})
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, c := range cases {
			check = (check*31 + beautifulSubstrings(c.text, c.k) + round) % 1000000007
		}
	}
	fmt.Printf("%d strings of 1000 letters, %d rounds: checksum %d\n", count, rounds, check)
}
