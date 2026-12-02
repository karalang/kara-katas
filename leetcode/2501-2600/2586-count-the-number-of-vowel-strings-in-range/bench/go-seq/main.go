// LeetCode #2586: Count the Number of Vowel Strings in Range -- the ★ arm
// in Go, benched: the same end test and the same workload as
// vowels.kara.
package main

import (
	"fmt"
	"strings"
)

func isVowel(c rune) bool {
	switch c {
	case 'a', 'e', 'i', 'o', 'u':
		return true
	}
	return false
}

func vowelStrings(words []string, left, right int64) int64 {
	var count int64
	for i := left; i <= right; i++ {
		word := []rune(words[i])
		if isVowel(word[0]) && isVowel(word[len(word)-1]) {
			count++
		}
	}
	return count
}

var seed int64 = 2586

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wide() int64 {
	hi := nextRandom()
	return hi*32768 + nextRandom()
}

func randomWord(n int64) string {
	const vowels = "aeiou"
	const letters = "abcdefghijklmnopqrstuvwxyz"
	var b strings.Builder
	for i := int64(0); i < n; i++ {
		if nextRandom()%2 == 0 {
			b.WriteByte(vowels[nextRandom()%5])
		} else {
			b.WriteByte(letters[nextRandom()%26])
		}
	}
	return b.String()
}

func main() {
	lists := make([][]string, 4)
	for l := range lists {
		lists[l] = make([]string, 100000)
		for i := range lists[l] {
			lists[l][i] = randomWord(nextRandom()%10 + 1)
		}
	}
	count := int64(len(lists))
	var check int64
	for pass := int64(0); pass < 50; pass++ {
		for l := range lists {
			at := wide() % 100000
			lists[l][at] = randomWord(nextRandom()%10 + 1)
		}
		start := check % count
		for i := int64(0); i < count; i++ {
			a := wide() % 100000
			b := wide() % 100000
			lo, hi := a, b
			if b < a {
				lo, hi = b, a
			}
			check = (check*31 + vowelStrings(lists[(start+i)%count], lo, hi) + pass) % 1000000007
		}
	}
	fmt.Printf("50 passes over 4 lists of 100000 words: checksum %d\n", check)
}
