// LeetCode #3297 -- the bench, in Go, the same as rearranged.kara: for
// each start the window grows until it holds every letter of word2 as
// often; every longer end works too, and the end never moves back.
package main

import "fmt"

func validSubstringCount(word1, word2 string) int64 {
	var need [26]int64
	for i := 0; i < len(word2); i++ {
		need[word2[i]-'a']++
	}
	missing := int64(len(word2))
	n := len(word1)
	var count int64
	end := 0
	for start := 0; start < n; start++ {
		for end < n && missing > 0 {
			c := word1[end] - 'a'
			if need[c] > 0 {
				missing--
			}
			need[c]--
			end++
		}
		if missing > 0 {
			break
		}
		count += int64(n - end + 1)
		c := word1[start] - 'a'
		need[c]++
		if need[c] > 0 {
			missing++
		}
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
	// 90 cases of a word of 100000 letters, the constraints' most, and a
	// word2 of 1 to 20, both over five letters, all drawn before any is
	// answered
	seed = 3297
	words1 := make([]string, 0, 90)
	words2 := make([]string, 0, 90)
	for c := 0; c < 90; c++ {
		words1 = append(words1, textOf(100000))
		length := 1 + nextRandom()%20
		words2 = append(words2, textOf(length))
	}
	var total, check int64
	for c := range words1 {
		count := validSubstringCount(words1[c], words2[c])
		total += count
		check = (check*31 + count) % 1000000007
	}
	fmt.Printf("90 cases of 100000 letters: substring sum %d, checksum %d\n", total, check)
}
