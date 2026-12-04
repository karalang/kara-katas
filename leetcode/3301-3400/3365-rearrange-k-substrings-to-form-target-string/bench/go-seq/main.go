// LeetCode #3365 -- the bench in Go, the ★ arm: s and t each cut into k
// pieces of the same length, counted in a map, up for each piece of s and
// down for each piece of t, every count back at 0.
package main

import (
	"fmt"
	"strings"
)

func isPossibleToRearrange(s, t string, k int) bool {
	m := len(s) / k
	counts := map[string]int64{}
	for i := 0; i < len(s); i += m {
		counts[s[i:i+m]]++
		counts[t[i:i+m]]--
	}
	for _, c := range counts {
		if c != 0 {
			return false
		}
	}
	return true
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 2 * 10^5 letters from the first 3, the constraints' most, and t as
	// s's pieces of 40 letters in another order, both drawn once; then 30
	// passes over every piece length m that divides 2 * 10^5, answering
	// with k = n / m
	seed := int64(3365)
	const n = 200000
	var b strings.Builder
	for i := 0; i < n; i++ {
		b.WriteByte(byte(97 + nextRandom(&seed)%3))
	}
	s := b.String()
	pieces := make([]string, n/40)
	for p := range pieces {
		pieces[p] = s[p*40 : p*40+40]
	}
	for i := len(pieces) - 1; i > 0; i-- {
		j := nextRandom(&seed) % int64(i+1)
		pieces[i], pieces[j] = pieces[j], pieces[i]
	}
	t := strings.Join(pieces, "")
	var lengths []int
	for m := 1; m <= n; m++ {
		if n%m == 0 {
			lengths = append(lengths, m)
		}
	}
	count := 0
	var check int64
	for pass := 0; pass < 30; pass++ {
		for _, m := range lengths {
			got := isPossibleToRearrange(s, t, n/m)
			if got {
				count++
				check = (check*31 + 2) % 1000000007
			} else {
				check = (check*31 + 1) % 1000000007
			}
		}
	}
	fmt.Printf("%d rounds over 200000 letters: %d true, checksum %d\n", 30*len(lengths), count, check)
}
