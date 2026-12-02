// LeetCode #2663: Lexicographically Smallest Beautiful String -- the ★ arm
// in Go, benched: the last place that can take a larger fitting letter
// takes the smallest, and every place after it the smallest that fits; the
// same workload as beautiful.kara.
package main

import (
	"fmt"
	"strings"
)

func fits(letters []int64, i int, c int64) bool {
	return (i < 1 || letters[i-1] != c) && (i < 2 || letters[i-2] != c)
}

func smallestBeautifulString(s string, k int64) string {
	letters := make([]int64, 0, len(s))
	for _, c := range s {
		letters = append(letters, int64(c)-'a')
	}
	n := len(letters)
	for i := n - 1; i >= 0; i-- {
		c := letters[i] + 1
		for c < k && !fits(letters, i, c) {
			c++
		}
		if c < k {
			letters[i] = c
			for j := i + 1; j < n; j++ {
				d := int64(0)
				for !fits(letters, j, d) {
					d++
				}
				letters[j] = d
			}
			var out strings.Builder
			out.Grow(n)
			for _, c := range letters {
				out.WriteByte(byte('a' + c))
			}
			return out.String()
		}
	}
	return ""
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func place(seed *int64, n int64) int64 {
	a := nextRandom(seed)
	b := nextRandom(seed)
	return (a*32768 + b) % n
}

func main() {
	n := 100000
	k := int64(4)
	seed := int64(2663)
	letters := make([]int64, 0, n)
	for i := 0; i < n; i++ {
		c := nextRandom(&seed) % k
		for (i >= 1 && letters[i-1] == c) || (i >= 2 && letters[i-2] == c) {
			c = nextRandom(&seed) % k
		}
		letters = append(letters, c)
	}
	var sb strings.Builder
	for _, c := range letters {
		sb.WriteByte(byte('a' + c))
	}
	s := sb.String()
	check := int64(0)
	for pass := int64(0); pass < 600; pass++ {
		p := int(place(&seed, int64(n)-10) + 10)
		tail := make([]int64, 0, n)
		for _, c := range s {
			tail = append(tail, int64(c)-'a')
		}
		for j := p; j < n; j++ {
			c := k - 1
			for tail[j-1] == c || tail[j-2] == c {
				c--
			}
			tail[j] = c
		}
		var tb strings.Builder
		tb.Grow(n)
		for _, c := range tail {
			tb.WriteByte(byte('a' + c))
		}
		answer := smallestBeautifulString(tb.String(), k)
		check = (check*1009 + int64(len(answer)) + pass) % 1000000007
		for j := 0; j < len(answer); j += 1000 {
			check = (check*31 + int64(answer[j])) % 1000000007
		}
		s = answer
	}
	fmt.Printf("600 passes over a string of 100000 letters: checksum %d\n", check)
}
