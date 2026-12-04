// LeetCode #3352 -- the bench in Go, the ★ arm: the operations each count
// of 1 bits needs to reach 1, binomials by Pascal's rule, and a walk
// along the bits of s adding `C(rest, c - ones)` at each 1 for the counts
// c that reach 1 in fewer than k operations.
package main

import (
	"fmt"
	"math/bits"
	"strings"
)

const mod = 1000000007

func countKReducibleNumbers(s string, k int64) int64 {
	n := len(s)
	steps := make([]int64, n+1)
	for c := 2; c <= n; c++ {
		steps[c] = steps[bits.OnesCount64(uint64(c))] + 1
	}
	choose := make([][]int64, n+1)
	for r := range choose {
		choose[r] = make([]int64, n+1)
	}
	for r := 0; r <= n; r++ {
		choose[r][0] = 1
		for j := 1; j <= r; j++ {
			choose[r][j] = (choose[r-1][j-1] + choose[r-1][j]) % mod
		}
	}
	var answer int64
	ones := 0
	for i := 0; i < n; i++ {
		if s[i] == '1' {
			rest := n - 1 - i
			for c := max(ones, 1); c <= n; c++ {
				if steps[c] < k && c-ones <= rest {
					answer = (answer + choose[rest][c-ones]) % mod
				}
			}
			ones++
		}
	}
	return answer
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 80 strings of 800 digits, the constraints' most, all drawn before any
	// is answered: a 1 and then random digits, with k from 1 to 5 by turns
	seed := int64(3352)
	type kase struct {
		s string
		k int64
	}
	var cases []kase
	for i := 0; i < 80; i++ {
		var b strings.Builder
		b.WriteByte('1')
		for j := 1; j < 800; j++ {
			if nextRandom(&seed)%2 == 1 {
				b.WriteByte('1')
			} else {
				b.WriteByte('0')
			}
		}
		cases = append(cases, kase{b.String(), int64(1 + i%5)})
	}
	var total, check int64
	for _, c := range cases {
		got := countKReducibleNumbers(c.s, c.k)
		total += got
		check = (check*31 + got) % 1000000007
	}
	fmt.Printf("%d strings of 800 digits: sum %d, checksum %d\n", len(cases), total, check)
}
