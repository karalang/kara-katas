// LeetCode #3079 bench -- the ★ arm: each value's digits peeled off,
// the largest times the repunit of as many ones as digits.
package main

import "fmt"

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func sumOfEncryptedInt(nums []int64) int64 {
	var sum int64
	for _, x := range nums {
		rest := x
		var largest, ones int64
		for rest > 0 {
			largest = max(largest, rest%10)
			ones = ones*10 + 1
			rest /= 10
		}
		sum += largest * ones
	}
	return sum
}

func main() {
	count, size, rounds := 200, 1000, 25
	seed := int64(3079)
	cases := make([][]int64, count)
	for c := 0; c < count; c++ {
		cases[c] = make([]int64, size)
		for i := range cases[c] {
			hi := nextRandom(&seed)
			lo := nextRandom(&seed)
			cases[c][i] = 1 + (hi*32768+lo)%1000000000
		}
	}
	var check int64
	for round := 0; round < rounds; round++ {
		for _, nums := range cases {
			check = (check*31 + sumOfEncryptedInt(nums)%1000000007 + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d arrays of %d values up to 10^9, %d rounds: checksum %d\n", count, size, rounds, check)
}
