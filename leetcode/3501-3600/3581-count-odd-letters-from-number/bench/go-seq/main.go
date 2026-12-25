// Bench for LeetCode #3581: the star arm on
// 500000 values generated in the loop from
// the LCG (seed 3581, continuing across
// values): each n is 1 + (hi * 32768 + lo)
// % 1000000000 from two draws, covering
// 1..=10^9. Generation is inside the timed
// region for every implementation. The sink
// folds every answer as check = (check *
// 131 + got % 1000000007) % 1000000007 and
// prints "500000 values: checksum N".

package main

import (
	"fmt"
	"math/bits"
)

var words = [10]string{
	"zero", "one", "two", "three", "four",
	"five", "six", "seven", "eight", "nine",
}

func countOddLetters(n int64) int64 {
	var mask int64
	x := n
	for {
		for _, c := range words[x%10] {
			mask ^= 1 << (c - 'a')
		}
		x /= 10
		if x == 0 {
			break
		}
	}
	return int64(bits.OnesCount64(uint64(mask)))
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(3581)
	var check int64
	for i := 0; i < 500000; i++ {
		hi := nextRandom(&seed)
		lo := nextRandom(&seed)
		n := 1 + (hi*32768+lo)%1000000000
		got := countOddLetters(n)
		check = (check*131 + got%1000000007) % 1000000007
	}
	fmt.Printf("500000 values: checksum %d\n", check)
}
