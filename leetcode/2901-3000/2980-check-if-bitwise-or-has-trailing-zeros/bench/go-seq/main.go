// LeetCode #2980: Check if Bitwise OR Has Trailing Zeros -- the bench twin
// of zeros.kara: two or more even numbers, counted until the second.
package main

import "fmt"

func hasTrailingZeros(nums []int64) bool {
	even := 0
	for _, x := range nums {
		if x%2 == 0 {
			even++
			if even == 2 {
				return true
			}
		}
	}
	return false
}

var seed int64 = 2980

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, rounds := 100000, int64(20)
	cases := make([][]int64, count)
	for c := range cases {
		cases[c] = make([]int64, 100)
		for i := range cases[c] {
			half := nextRandom() % 50
			if nextRandom()%50 == 0 {
				cases[c][i] = 2*half + 2
			} else {
				cases[c][i] = 2*half + 1
			}
		}
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for _, nums := range cases {
			v := int64(1)
			if hasTrailingZeros(nums) {
				v = 2
			}
			check = (check*31 + v + round) % 1000000007
		}
	}
	fmt.Printf("%d lists of 100 numbers, %d rounds: checksum %d\n", count, rounds, check)
}
