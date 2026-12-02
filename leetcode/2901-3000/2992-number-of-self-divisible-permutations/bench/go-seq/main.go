// LeetCode #2992: Number of Self-Divisible Permutations -- the bench
// twin of perms.kara: ★ over every n from 1 to 12, 3000 rounds.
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

func selfDivisiblePermutationCount(n int64) int64 {
	full := int64(1) << n
	ways := make([]int64, full)
	ways[0] = 1
	for mask := int64(0); mask < full; mask++ {
		if ways[mask] == 0 {
			continue
		}
		place := int64(bits.OnesCount64(uint64(mask))) + 1
		for v := int64(1); v <= n; v++ {
			if mask&(int64(1)<<(v-1)) == 0 && gcd(v, place) == 1 {
				ways[mask|(int64(1)<<(v-1))] += ways[mask]
			}
		}
	}
	return ways[full-1]
}

func main() {
	rounds := int64(3000)
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for n := int64(1); n <= 12; n++ {
			check = (check*31 + selfDivisiblePermutationCount(n) + round) % 1000000007
		}
	}
	fmt.Printf("n from 1 to 12, %d rounds: checksum %d\n", rounds, check)
}
