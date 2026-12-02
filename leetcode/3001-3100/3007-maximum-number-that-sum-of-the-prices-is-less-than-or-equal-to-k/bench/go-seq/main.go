// LeetCode #3007: Maximum Number That Sum of the Prices Is Less Than or
// Equal to K -- the bench twin of cheap.kara: the prices of 1 to n summed
// bit by bit, and a binary search for the largest n within k.
package main

import "fmt"

func accumulated(n, x int64) int64 {
	total := int64(0)
	for j := x - 1; j < 60 && int64(1)<<j <= n; j += x {
		cycle := int64(1) << (j + 1)
		half := int64(1) << j
		rest := (n+1)%cycle - half
		if rest < 0 {
			rest = 0
		}
		total += (n+1)/cycle*half + rest
	}
	return total
}

func findMaximumNumber(k, x int64) int64 {
	lo, hi := int64(0), int64(1)<<56
	for lo < hi {
		mid := lo + (hi-lo+1)/2
		if accumulated(mid, x) <= k {
			lo = mid
		} else {
			hi = mid - 1
		}
	}
	return lo
}

var seed int64 = 3007

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, rounds := 50000, int64(2)
	type kase struct{ k, x int64 }
	cases := make([]kase, 0, count)
	for c := 0; c < count; c++ {
		k := int64(0)
		for d := 0; d < 15; d++ {
			k = k*10 + nextRandom()%10
		}
		if k < 1 {
			k = 1
		}
		cases = append(cases, kase{k, 1 + nextRandom()%8})
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for _, cs := range cases {
			check = (check*31 + findMaximumNumber(cs.k, cs.x)%1000000007 + round) % 1000000007
		}
	}
	fmt.Printf("%d cases of 15 digits, %d rounds: checksum %d\n", count, rounds, check)
}
