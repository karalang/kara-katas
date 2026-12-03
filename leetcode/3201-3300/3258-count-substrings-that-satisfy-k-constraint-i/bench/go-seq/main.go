// LeetCode #3258 -- a sliding window: a substring that satisfies the
// k-constraint still does with a digit dropped from its left, so for
// each right end the valid left ends form a run up to it. The window
// keeps a count of each digit and drops digits from its left while both
// counts are over k; every left end inside it counts. O(n)

package main

import (
	"fmt"
	"strings"
)

func countKConstraintSubstrings(s string, k int64) int64 {
	digits := []rune(s)
	count := [2]int64{}
	left := 0
	total := int64(0)
	for right, c := range digits {
		if c == '1' {
			count[1]++
		} else {
			count[0]++
		}
		for count[0] > k && count[1] > k {
			if digits[left] == '1' {
				count[1]--
			} else {
				count[0]--
			}
			left++
		}
		total += int64(right - left + 1)
	}
	return total
}

var seed int64 = 3258

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func digitsOf(count int, oneIn int64) string {
	// each digit a 1 one time in oneIn, else a 0
	var b strings.Builder
	for i := 0; i < count; i++ {
		if nextRandom()%oneIn == 0 {
			b.WriteByte('1')
		} else {
			b.WriteByte('0')
		}
	}
	return b.String()
}

func main() {
	// 200000 strings of 50 digits, the constraints' most, a 1 one time in
	// 1 to 4, each with k from 1 to 10, all drawn before any is answered
	type benchCase struct {
		s string
		k int64
	}
	cases := make([]benchCase, 0, 200000)
	for c := 0; c < 200000; c++ {
		oneIn := 1 + nextRandom()%4
		s := digitsOf(50, oneIn)
		cases = append(cases, benchCase{s, 1 + nextRandom()%10})
	}
	total, check := int64(0), int64(0)
	for _, bc := range cases {
		substrings := countKConstraintSubstrings(bc.s, bc.k)
		total += substrings
		check = (check*31 + substrings + bc.k) % 1000000007
	}
	fmt.Printf("200000 strings of 50 digits: substring sum %d, checksum %d\n", total, check)
}
