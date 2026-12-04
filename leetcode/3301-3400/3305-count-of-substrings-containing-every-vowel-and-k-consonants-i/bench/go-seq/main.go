// LeetCode #3305 -- the bench, in Go, the same as substrings.kara: every
// start, extended one letter at a time, with a count per vowel and of
// consonants; a substring counted when all five vowels are in and the
// consonants are exactly k, and the start given up once they pass k.
package main

import "fmt"

func vowelIndex(c byte) int {
	switch c {
	case 'a':
		return 0
	case 'e':
		return 1
	case 'i':
		return 2
	case 'o':
		return 3
	case 'u':
		return 4
	}
	return -1
}

func countOfSubstrings(word string, k int64) int64 {
	n := len(word)
	var count int64
	for start := 0; start < n; start++ {
		var seen [5]int64
		kinds := 0
		var consonants int64
		for end := start; end < n; end++ {
			v := vowelIndex(word[end])
			if v < 0 {
				consonants++
				if consonants > k {
					break
				}
			} else {
				if seen[v] == 0 {
					kinds++
				}
				seen[v]++
			}
			if kinds == 5 && consonants == k {
				count++
			}
		}
	}
	return count
}

var seed int64

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	// 4000 words of 250 letters, the constraints' most, over the vowels
	// and two consonants, each with k from 0 to 19, all drawn before any
	// is answered
	seed = 3305
	letters := "aeioubc"
	words := make([]string, 0, 4000)
	ks := make([]int64, 0, 4000)
	for c := 0; c < 4000; c++ {
		word := make([]byte, 250)
		for i := range word {
			word[i] = letters[nextRandom()%7]
		}
		words = append(words, string(word))
		ks = append(ks, nextRandom()%20)
	}
	var total, check int64
	for c, word := range words {
		count := countOfSubstrings(word, ks[c])
		total += count
		check = (check*31 + count + 1) % 1000000007
	}
	fmt.Printf("4000 words of 250 letters: count sum %d, checksum %d\n", total, check)
}
