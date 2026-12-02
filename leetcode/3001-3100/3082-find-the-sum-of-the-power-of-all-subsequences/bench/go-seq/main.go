// LeetCode #3082 bench -- the ★ arm: each value out of both, in the
// outer subsequence only, or in both; ways[s] over the inner sums
// doubles and takes in the ways that reach s with the value.
package main

import "fmt"

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func sumOfPower(nums []int64, k int64) int64 {
	const modulus = 1000000007
	ways := make([]int64, k+1)
	ways[0] = 1
	for _, x := range nums {
		for s := k; s >= 0; s-- {
			var with int64
			if s >= x {
				with = ways[s-x]
			}
			ways[s] = (2*ways[s] + with) % modulus
		}
	}
	return ways[k]
}

func main() {
	count, size, k, rounds := 500, 100, int64(100), 10
	seed := int64(3082)
	cases := make([][]int64, count)
	for c := 0; c < count; c++ {
		cases[c] = make([]int64, size)
		for i := range cases[c] {
			cases[c][i] = 1 + nextRandom(&seed)%60
		}
	}
	var check int64
	for round := 0; round < rounds; round++ {
		for _, nums := range cases {
			check = (check*31 + sumOfPower(nums, k) + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d arrays of %d values up to 60 with k = %d, %d rounds: checksum %d\n", count, size, k, rounds, check)
}
