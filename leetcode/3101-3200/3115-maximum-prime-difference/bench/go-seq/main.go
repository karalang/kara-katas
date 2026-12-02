// LeetCode #3115 bench -- the ★ arm: a sieve up to 100, then the first
// prime from the left and the first from the right.
package main

import "fmt"

func maximumPrimeDifference(nums []int64) int64 {
	prime := make([]bool, 101)
	for i := range prime {
		prime[i] = true
	}
	prime[0], prime[1] = false, false
	for p := 2; p <= 10; p++ {
		if prime[p] {
			for m := p * p; m <= 100; m += p {
				prime[m] = false
			}
		}
	}
	first := 0
	for !prime[nums[first]] {
		first++
	}
	last := len(nums) - 1
	for !prime[nums[last]] {
		last--
	}
	return int64(last - first)
}

var seed int64 = 3115

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, n := 30, 500000
	composite := []int64{1, 4, 6, 8, 9, 10}
	// the first and last two fifths hold no prime, so each scan walks
	// two fifths of the array; the middle fifth is any value from 1 to 100
	cases := make([][]int64, count)
	for c := range cases {
		cases[c] = make([]int64, n)
		for i := range cases[c] {
			if i < 2*n/5 || i >= 3*n/5 {
				cases[c][i] = composite[nextRandom()%6]
			} else {
				cases[c][i] = 1 + nextRandom()%100
			}
		}
	}
	check := int64(0)
	for _, nums := range cases {
		check = (check*31 + maximumPrimeDifference(nums)) % 1000000007
	}
	fmt.Printf("%d arrays of %d values: checksum %d\n", count, n, check)
}
