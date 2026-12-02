// LeetCode #1900: The Earliest and Latest Rounds Where Players Compete --
// the bench in Go: the ★ arm over 73080 calls, twenty times the number of
// inputs the constraints allow, every input listed once and each call's
// drawn from the checksum so far.
package main

import (
	"fmt"
	"math"
)

type pair struct{ x, y int64 }

func nextRounds(n, a, b int64) []pair {
	place := func(w int64, p pair) pair {
		if w < a {
			return pair{p.x + 1, p.y}
		} else if w < b {
			return pair{p.x, p.y + 1}
		}
		return p
	}
	reach := []pair{{0, 0}}
	for p := int64(1); p <= n/2; p++ {
		q := n + 1 - p
		if p == a || p == b || q == a || q == b {
			continue
		}
		next := []pair{}
		for _, r := range reach {
			for _, w := range [2]int64{p, q} {
				np := place(w, r)
				found := false
				for _, u := range next {
					if u == np {
						found = true
						break
					}
				}
				if !found {
					next = append(next, np)
				}
			}
		}
		reach = next
	}
	if n%2 == 1 {
		c := (n + 1) / 2
		if c != a && c != b {
			for k := range reach {
				reach[k] = place(c, reach[k])
			}
		}
	}
	out := make([]pair, len(reach))
	for k, r := range reach {
		out[k] = pair{r.x + 1, r.x + r.y + 2}
	}
	return out
}

func rounds(n, a, b int64, memo map[[3]int64]pair) pair {
	if a+b == n+1 {
		return pair{1, 1}
	}
	if r, ok := memo[[3]int64{n, a, b}]; ok {
		return r
	}
	earliest, latest := int64(math.MaxInt64), int64(0)
	for _, nx := range nextRounds(n, a, b) {
		r := rounds((n+1)/2, nx.x, nx.y, memo)
		if r.x+1 < earliest {
			earliest = r.x + 1
		}
		if r.y+1 > latest {
			latest = r.y + 1
		}
	}
	memo[[3]int64{n, a, b}] = pair{earliest, latest}
	return pair{earliest, latest}
}

func earliestAndLatest(n, first, second int64) []int64 {
	r := rounds(n, first, second, map[[3]int64]pair{})
	return []int64{r.x, r.y}
}

func main() {
	inputs := [][3]int64{}
	for n := int64(2); n < 29; n++ {
		for a := int64(1); a < n; a++ {
			for b := a + 1; b <= n; b++ {
				inputs = append(inputs, [3]int64{n, a, b})
			}
		}
	}
	var check int64
	for call := int64(0); call < 73080; call++ {
		in := inputs[(check*7+call)%int64(len(inputs))]
		r := earliestAndLatest(in[0], in[1], in[2])
		check = (check*31 + r[0]*7 + r[1]) % 1000000007
	}
	fmt.Printf("73080 calls: checksum %d\n", check)
}
