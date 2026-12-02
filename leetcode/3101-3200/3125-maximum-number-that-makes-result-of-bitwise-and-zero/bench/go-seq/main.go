// LeetCode #3125 bench -- the ★ arm: the highest power of two in n, read
// off its leading zeros, less one.
package main

import (
	"fmt"
	"math/bits"
)

func maxNumber(n int64) int64 {
	top := int64(1) << (63 - bits.LeadingZeros64(uint64(n)))
	return top - 1
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	count := 2000000
	seed := int64(3125)
	numbers := make([]int64, count)
	for i := range numbers {
		wide := nextRandom(&seed) << 45
		wide += nextRandom(&seed) << 30
		wide += nextRandom(&seed) << 15
		wide += nextRandom(&seed)
		numbers[i] = 1 + (wide >> (nextRandom(&seed) % 60))
	}
	check := int64(0)
	for r := 0; r < 5; r++ {
		for _, n := range numbers {
			check = (check*31 + maxNumber(n)%1000000007) % 1000000007
		}
	}
	fmt.Printf("%d numbers, 5 rounds: checksum %d\n", count, check)
}
