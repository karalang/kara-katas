// LeetCode #3088 bench -- the ★ arm's mirror: the letters sorted, and
// each place from the middle on that faces its own letter swapped past
// the run.
package main

import (
	"fmt"
	"sort"
)

func makeAntiPalindrome(s string) string {
	t := []rune(s)
	sort.Slice(t, func(a, b int) bool { return t[a] < t[b] })
	n := len(t)
	m := n / 2
	i, j := m, m
	for j < n && t[j] == t[m] {
		j++
	}
	for i < n && t[i] == t[n-1-i] {
		if j >= n {
			return "-1"
		}
		t[i], t[j] = t[j], t[i]
		i++
		j++
	}
	return string(t)
}

var seed int64 = 3088

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size := 50, 200000
	letters := []rune("abc")
	cases := make([]string, count)
	for c := range cases {
		s := make([]rune, size)
		for j := range s {
			s[j] = letters[nextRandom()%3]
		}
		cases[c] = string(s)
	}
	var check int64
	for _, s := range cases {
		for _, b := range []byte(makeAntiPalindrome(s)) {
			check = (check*131 + int64(b)) % 1000000007
		}
	}
	fmt.Printf("%d strings of %d letters: checksum %d\n", count, size, check)
}
