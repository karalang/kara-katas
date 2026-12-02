// LeetCode #3021: Alice and Bob Playing Flower Game -- the bench twin of
// flowers.kara: half the n * m pairs, rounded down, have an odd sum.
package main

import "fmt"

func flowerGame(n, m int64) int64 { return n * m / 2 }

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, rounds = 1000000, int64(10)
	seed := int64(3021)
	ns := make([]int64, count)
	ms := make([]int64, count)
	for c := 0; c < count; c++ {
		ns[c] = 1 + nextRandom(&seed)%100000
		ms[c] = 1 + nextRandom(&seed)%100000
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := 0; c < count; c++ {
			check = (check*31 + flowerGame(ns[c], ms[c]) + round) % 1000000007
		}
	}
	fmt.Printf("%d games, %d rounds: checksum %d\n", count, rounds, check)
}
