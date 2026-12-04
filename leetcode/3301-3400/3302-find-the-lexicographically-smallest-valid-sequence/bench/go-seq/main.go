// LeetCode #3302 -- the bench, in Go, the same as sequence.kara: reach[i]
// is the first index of word2 whose tail word1[i:] holds as a
// subsequence; walking word1, a matching letter is taken, and a
// different one is taken as the one change while the change is unused
// and the rest of word2 fits in what follows.
package main

import (
	"fmt"
	"strings"
)

func validSequence(word1, word2 string) []int64 {
	n := len(word1)
	m := len(word2)
	reach := make([]int, n+1)
	reach[n] = m
	j := m
	for i := n - 1; i >= 0; i-- {
		if j > 0 && word1[i] == word2[j-1] {
			j--
		}
		reach[i] = j
	}
	var picked []int64
	changed := false
	j = 0
	for i := 0; i < n; i++ {
		if j == m {
			break
		}
		if word1[i] == word2[j] {
			picked = append(picked, int64(i))
			j++
		} else if !changed && reach[i+1] <= j+1 {
			picked = append(picked, int64(i))
			changed = true
			j++
		}
	}
	if j == m {
		return picked
	}
	return nil
}

var seed int64

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func textOf(length, letters int64) string {
	var text strings.Builder
	for i := int64(0); i < length; i++ {
		text.WriteByte(byte(97 + nextRandom()%letters))
	}
	return text.String()
}

func main() {
	// 30 cases of a word1 of 300000 letters, the constraints' most, over
	// three letters, and a word2 of 100000 drawn the same way, all drawn
	// before any is answered
	seed = 3302
	words1 := make([]string, 0, 30)
	words2 := make([]string, 0, 30)
	for c := 0; c < 30; c++ {
		words1 = append(words1, textOf(300000, 3))
		words2 = append(words2, textOf(100000, 3))
	}
	var total, check int64
	for c := range words1 {
		picked := validSequence(words1[c], words2[c])
		total += int64(len(picked))
		for _, i := range picked {
			check = (check*31 + i + 1) % 1000000007
		}
	}
	fmt.Printf("30 cases of 300000 and 100000 letters: length sum %d, checksum %d\n", total, check)
}
