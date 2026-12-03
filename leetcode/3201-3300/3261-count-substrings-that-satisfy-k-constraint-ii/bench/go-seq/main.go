// LeetCode #3261 -- a sliding window gives, for each right end i, the
// smallest left end left[i] whose substring to i satisfies the
// k-constraint; left never moves back. In a range [l, r] the right ends
// whose left[i] falls before l count every start from l, i - l + 1 of
// them, and they come first since left only grows; the rest count
// i - left[i] + 1, summed from a prefix table. A binary search finds
// the boundary. O(n + q log n)

package main

import (
	"fmt"
	"strings"
)

func countKConstraintSubstrings(s string, k int64, queries [][]int64) []int64 {
	digits := []rune(s)
	n := len(digits)
	left := make([]int64, n)
	// prefix[i]: the sum of i - left[i] + 1 over right ends before i
	prefix := make([]int64, n+1)
	count := [2]int64{}
	start := 0
	for i := 0; i < n; i++ {
		if digits[i] == '1' {
			count[1]++
		} else {
			count[0]++
		}
		for count[0] > k && count[1] > k {
			if digits[start] == '1' {
				count[1]--
			} else {
				count[0]--
			}
			start++
		}
		left[i] = int64(start)
		prefix[i+1] = prefix[i] + int64(i-start+1)
	}
	answers := []int64{}
	for _, query := range queries {
		l, r := query[0], query[1]
		// the first right end in l .. r whose left end is at or after l
		low, high := l, r+1
		for low < high {
			middle := (low + high) / 2
			if left[middle] >= l {
				high = middle
			} else {
				low = middle + 1
			}
		}
		cut := low
		// right ends l .. cut - 1 count 1, 2, .., cut - l starts
		length := cut - l
		answers = append(answers, length*(length+1)/2+prefix[r+1]-prefix[cut])
	}
	return answers
}

var seed int64 = 3261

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

func randomQueries(n int64, count int) [][]int64 {
	// count ranges [l, r] inside 0 .. n - 1; a bound is drawn from two
	// random numbers, since one reaches only 32767
	queries := make([][]int64, 0, count)
	for j := 0; j < count; j++ {
		x := nextRandom()
		y := nextRandom()
		a := (x*32768 + y) % n
		x = nextRandom()
		y = nextRandom()
		b := (x*32768 + y) % n
		queries = append(queries, []int64{min(a, b), max(a, b)})
	}
	return queries
}

func main() {
	// 12 strings of 100000 digits with 100000 ranges each, the
	// constraints' most, a 1 one time in 1 to 4, k from 1 to 100, all
	// drawn before any is answered
	type benchCase struct {
		s       string
		k       int64
		queries [][]int64
	}
	cases := make([]benchCase, 0, 12)
	for c := 0; c < 12; c++ {
		oneIn := 1 + nextRandom()%4
		s := digitsOf(100000, oneIn)
		k := 1 + nextRandom()%100
		cases = append(cases, benchCase{s, k, randomQueries(100000, 100000)})
	}
	total, check := int64(0), int64(0)
	for _, bc := range cases {
		for _, a := range countKConstraintSubstrings(bc.s, bc.k, bc.queries) {
			total += a
			check = (check*31 + a) % 1000000007
		}
	}
	fmt.Printf("12 strings of 100000 digits, 100000 ranges each: substring sum %d, checksum %d\n", total, check)
}
