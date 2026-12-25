// Bench for LeetCode #3591: the star arm on
// 30000 cases of n = 100 (the constraint
// ceiling), generated in the loop. In case c
// the base value at index i is
// ((i % 25) * 37 + c * 17) % 101: each
// residue i % 25 occurs exactly four times
// and r -> (37r + 17c) % 101 is injective
// for r in 0..24, so the base case has 25
// values with frequency 4 each -- composite,
// so the answer is false and the scan of the
// frequency table runs to the end. In every
// third case (c % 3 == 0) the first two
// slots are stolen to the value 100, leaving
// their base values with frequency 3 (prime)
// and giving 100 two extra occurrences, so
// exactly those cases answer true. Scaling
// is by many in-constraint cases, since one
// case is capped at n = 100. Generation is
// inside the timed region for every
// implementation. The sink folds every
// answer as check = (check * 131 + bit) %
// 1000000007, bit 1 for true and 0 for
// false, and prints "30000 cases: checksum
// N".

package main

import "fmt"

func hasPrimeFrequency(nums []int64) bool {
	n := int64(len(nums))
	isPrime := make([]bool, n+1)
	for i := range isPrime {
		isPrime[i] = true
	}
	isPrime[0] = false
	if n >= 1 {
		isPrime[1] = false
	}
	for p := int64(2); p*p <= n; p++ {
		if isPrime[p] {
			for m := p * p; m <= n; m += p {
				isPrime[m] = false
			}
		}
	}
	counts := make([]int64, 101)
	for _, x := range nums {
		counts[x]++
	}
	for _, c := range counts {
		if c >= 2 && isPrime[c] {
			return true
		}
	}
	return false
}

func main() {
	var check int64
	for c := int64(0); c < 30000; c++ {
		nums := make([]int64, 0, 100)
		for i := int64(0); i < 100; i++ {
			if c%3 == 0 && i < 2 {
				nums = append(nums, 100)
			} else {
				nums = append(nums, ((i%25)*37+c*17)%101)
			}
		}
		var bit int64
		if hasPrimeFrequency(nums) {
			bit = 1
		}
		check = (check*131 + bit) % 1000000007
	}
	fmt.Printf("30000 cases: checksum %d\n", check)
}
