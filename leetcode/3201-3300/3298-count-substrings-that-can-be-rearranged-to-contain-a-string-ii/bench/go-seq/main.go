// LeetCode #3298 -- the bench, in Go, the same as contain.kara: counted
// by the end of the window; `short` counts the letters whose copies the
// window still lacks, and once none is short the start is pushed right
// until one is.
package main

import "fmt"

func validSubstringCount(word1, word2 string) int64 {
	var lack [26]int64
	for i := 0; i < len(word2); i++ {
		lack[word2[i]-'a']++
	}
	short := 0
	for _, l := range lack {
		if l > 0 {
			short++
		}
	}
	start := 0
	var count int64
	for end := 0; end < len(word1); end++ {
		c := word1[end] - 'a'
		lack[c]--
		if lack[c] == 0 {
			short--
		}
		for short == 0 {
			first := word1[start] - 'a'
			lack[first]++
			if lack[first] > 0 {
				short++
			}
			start++
		}
		count += int64(start)
	}
	return count
}

var seed int64

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func textOf(length int64) string {
	text := make([]byte, length)
	for i := range text {
		text[i] = byte(97 + nextRandom()%5)
	}
	return string(text)
}

func main() {
	// 10 cases of a word of 1000000 letters, the constraints' most, and a
	// word2 of 1 to 20, both over five letters, all drawn before any is
	// answered
	seed = 3298
	words1 := make([]string, 0, 10)
	words2 := make([]string, 0, 10)
	for c := 0; c < 10; c++ {
		words1 = append(words1, textOf(1000000))
		length := 1 + nextRandom()%20
		words2 = append(words2, textOf(length))
	}
	var total, check int64
	for c := range words1 {
		count := validSubstringCount(words1[c], words2[c])
		total += count
		check = (check*31 + count) % 1000000007
	}
	fmt.Printf("10 cases of 1000000 letters: substring sum %d, checksum %d\n", total, check)
}
