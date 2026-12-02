// LeetCode #3116 bench -- the ★ arm: binary search on the amount, the
// reachable amounts up to x counted by inclusion-exclusion over the
// subsets of denominations, each subset's lcm built from the subset
// without its lowest bit.
package main

import (
	"fmt"
	"math/bits"
)

func gcd(a, b int64) int64 {
	if b == 0 {
		return a
	}
	return gcd(b, a%b)
}

func findKthSmallest(coins []int64, k int64) int64 {
	m := len(coins)
	lcm := make([]int64, 1<<m)
	sign := make([]int64, 1<<m)
	lcm[0], sign[0] = 1, -1
	smallest := coins[0]
	for _, c := range coins {
		if c < smallest {
			smallest = c
		}
	}
	for mask := 1; mask < 1<<m; mask++ {
		low := mask & -mask
		rest := mask ^ low
		c := coins[bits.TrailingZeros(uint(low))]
		lcm[mask] = lcm[rest] / gcd(lcm[rest], c) * c
		sign[mask] = -sign[rest]
	}
	lo, hi := int64(1), smallest*k
	for lo < hi {
		middle := lo + (hi-lo)/2
		reach := int64(0)
		for mask := 1; mask < 1<<m; mask++ {
			reach += sign[mask] * (middle / lcm[mask])
		}
		if reach >= k {
			hi = middle
		} else {
			lo = middle + 1
		}
	}
	return lo
}

var seed int64 = 3116

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, m := 6000, 8
	// 8 different denominations from 1 to 25, k up to 2 * 10^9
	type query struct {
		coins []int64
		k     int64
	}
	cases := make([]query, 0, count)
	for c := 0; c < count; c++ {
		coins := []int64{}
		for len(coins) < m {
			v := 1 + nextRandom()%25
			seen := false
			for _, x := range coins {
				if x == v {
					seen = true
				}
			}
			if !seen {
				coins = append(coins, v)
			}
		}
		high := nextRandom()
		low := nextRandom()
		cases = append(cases, query{coins, 1 + (high*65536+low)%2000000000})
	}
	check := int64(0)
	for _, q := range cases {
		check = (check*31 + findKthSmallest(q.coins, q.k)) % 1000000007
	}
	fmt.Printf("%d sets of %d denominations: checksum %d\n", count, m, check)
}
