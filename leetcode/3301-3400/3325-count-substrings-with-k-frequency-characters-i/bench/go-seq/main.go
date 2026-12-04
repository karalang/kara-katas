// LeetCode #3325 -- the bench in Go, the ★ arm: one sliding window; for
// each end, the start moves on while the end's letter occurs k times in
// the window, and every start before it is counted. 640 words of 3000
// letters, 20 questions each.
package main

import (
	"fmt"
	"strings"
)

func numberOfSubstrings(s string, k int64) int64 {
	var count [26]int64
	left := 0
	var total int64
	for i := 0; i < len(s); i++ {
		c := s[i] - 'a'
		count[c]++
		for count[c] >= k {
			count[s[left]-'a']--
			left++
		}
		total += int64(left)
	}
	return total
}

var seed int64 = 3325

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func randomWord(n int, top int64) string {
	letters := "abcdefghijklmnopqrstuvwxyz"
	var b strings.Builder
	for i := 0; i < n; i++ {
		at := nextRandom() % top
		b.WriteString(letters[at : at+1])
	}
	return b.String()
}

func main() {
	// 640 words of 3000 letters, the constraints' most, each from the
	// first 1 to 26 letters, each asked for 20 values of k from 1 to 100,
	// all drawn before any is answered
	type tcase struct {
		s  string
		ks []int64
	}
	var cases []tcase
	for i := 0; i < 640; i++ {
		top := 1 + nextRandom()%26
		s := randomWord(3000, top)
		ks := make([]int64, 20)
		for q := range ks {
			ks[q] = 1 + nextRandom()%100
		}
		cases = append(cases, tcase{s, ks})
	}
	var total, check int64
	for _, c := range cases {
		for _, k := range c.ks {
			count := numberOfSubstrings(c.s, k)
			total += count
			check = (check*31 + count) % 1000000007
		}
	}
	fmt.Printf("%d words of 3000 letters, 20 questions each: sum %d, checksum %d\n", len(cases), total, check)
}
