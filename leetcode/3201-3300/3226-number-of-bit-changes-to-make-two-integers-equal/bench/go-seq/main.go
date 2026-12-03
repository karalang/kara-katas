// LeetCode #3226 -- a change only clears a 1 bit of n, so k must sit
// inside n (n & k == k), and then every bit of n that k lacks is one
// change: the set bits of n ^ k. O(1)
package main

import (
	"fmt"
	"math/bits"
)

func minChanges(n, k int64) int64 {
	if n&k == k {
		return int64(bits.OnesCount64(uint64(n ^ k)))
	}
	return -1
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(3226)
	type pair struct{ n, k int64 }
	pairs := make([]pair, 0, 100000)
	for i := 0; i < 100000; i++ {
		a := nextRandom(&seed)
		n := 1 + (a*32768+nextRandom(&seed))%1000000
		a = nextRandom(&seed)
		k := 1 + (a*32768+nextRandom(&seed))%1000000
		if nextRandom(&seed)%2 == 0 {
			k = max(n&k, 1)
		}
		pairs = append(pairs, pair{n, k})
	}
	var total, check int64
	for r := 0; r < 200; r++ {
		for _, p := range pairs {
			c := minChanges(p.n, p.k)
			total += c
			check = (check*31 + c + 2) % 1000000007
		}
	}
	fmt.Printf("100000 pairs, 200 rounds: answer sum %d, checksum %d\n", total, check)
}
