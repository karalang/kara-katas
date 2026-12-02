// LeetCode #2982: Find Longest Special Substring That Occurs Thrice II --
// the bench twin of special.kara: each letter's three longest runs
// a >= b >= c give max(a - 2, min(a - 1, b), c).
package main

import "fmt"

func maximumLength(s string) int64 {
	top := make([][]int64, 26)
	for i := range top {
		top[i] = []int64{0, 0, 0}
	}
	i := 0
	for i < len(s) {
		j := i
		for j < len(s) && s[j] == s[i] {
			j++
		}
		c := s[i] - 'a'
		run := int64(j - i)
		for k := 0; k < 3; k++ {
			if run > top[c][k] {
				top[c][k], run = run, top[c][k]
			}
		}
		i = j
	}
	best := int64(0)
	for _, runs := range top {
		a, b, c := runs[0], runs[1], runs[2]
		best = max(best, a-2, min(b, a-1), c)
	}
	if best > 0 {
		return best
	}
	return -1
}

var seed int64 = 2982

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, rounds := 20, int64(5)
	cases := make([]string, count)
	for k := range cases {
		b := make([]byte, 500000)
		c := int64(0)
		for i := range b {
			if i == 0 || nextRandom()%10 >= 9 {
				c = nextRandom() % 3
			}
			b[i] = byte('a' + c)
		}
		cases[k] = string(b)
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for _, s := range cases {
			check = (check*31 + maximumLength(s) + 1 + round) % 1000000007
		}
	}
	fmt.Printf("%d strings of 500000 letters, %d rounds: checksum %d\n", count, rounds, check)
}
