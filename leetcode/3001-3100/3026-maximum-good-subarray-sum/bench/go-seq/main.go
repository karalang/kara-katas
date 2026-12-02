// LeetCode #3026: Maximum Good Subarray Sum -- the bench twin of
// good.kara: prefix sums, and a map from each value to the least prefix
// sum met just before it.
package main

import "fmt"

func maximumSubarraySum(nums []int64, k int64) int64 {
	least := map[int64]int64{}
	var prefix, best int64
	found := false
	for _, x := range nums {
		before := prefix
		if p, ok := least[x]; !ok || p > before {
			least[x] = before
		}
		prefix += x
		for _, start := range [2]int64{x - k, x + k} {
			if p, ok := least[start]; ok {
				sum := prefix - p
				if !found || sum > best {
					best = sum
					found = true
				}
			}
		}
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, n, rounds = 20, int64(100000), int64(5)
	seed := int64(3026)
	cases := make([][]int64, count)
	ks := make([]int64, count)
	for c := 0; c < count; c++ {
		cases[c] = make([]int64, n)
		for i := range cases[c] {
			cases[c][i] = (nextRandom(&seed)%20001 - 10000) * 50000
		}
		a := nextRandom(&seed) % n
		b := nextRandom(&seed) % n
		gap := cases[c][a] - cases[c][b]
		if gap < 0 {
			gap = -gap
		}
		if gap == 0 {
			gap = 1
		}
		ks[c] = gap
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := 0; c < count; c++ {
			check = ((check*31+maximumSubarraySum(cases[c], ks[c])+round)%1000000007 + 1000000007) % 1000000007
		}
	}
	fmt.Printf("%d arrays of %d values, %d rounds: checksum %d\n", count, n, rounds, check)
}
