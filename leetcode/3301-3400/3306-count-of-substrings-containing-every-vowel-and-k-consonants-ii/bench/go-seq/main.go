// LeetCode #3306 -- the bench, in Go, the same as substrings.kara: exactly
// k consonants as at least k minus at least k + 1, each a sliding window
// whose left edge moves on while it holds every vowel and enough
// consonants, the edge then being the count for that right end.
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

func atLeast(letters string, bound int64) int64 {
	var seen [5]int64
	kinds := 0
	var consonants, count int64
	left := 0
	for right := 0; right < len(letters); right++ {
		v := vowelIndex(letters[right])
		if v < 0 {
			consonants++
		} else {
			if seen[v] == 0 {
				kinds++
			}
			seen[v]++
		}
		for kinds == 5 && consonants >= bound {
			w := vowelIndex(letters[left])
			if w < 0 {
				consonants--
			} else {
				seen[w]--
				if seen[w] == 0 {
					kinds--
				}
			}
			left++
		}
		count += int64(left)
	}
	return count
}

func countOfSubstrings(word string, k int64) int64 {
	return atLeast(word, k) - atLeast(word, k+1)
}

var seed int64

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	// 30 words of 200000 letters, the constraints' most, over the vowels
	// and two consonants, each with k from 0 to 99, all drawn before any
	// is answered
	seed = 3306
	letters := "aeioubc"
	words := make([]string, 0, 30)
	ks := make([]int64, 0, 30)
	for c := 0; c < 30; c++ {
		word := make([]byte, 200000)
		for i := range word {
			word[i] = letters[nextRandom()%7]
		}
		words = append(words, string(word))
		ks = append(ks, nextRandom()%100)
	}
	var total, check int64
	for c, word := range words {
		count := countOfSubstrings(word, ks[c])
		total += count
		check = (check*31 + count + 1) % 1000000007
	}
	fmt.Printf("30 words of 200000 letters: count sum %d, checksum %d\n", total, check)
}
