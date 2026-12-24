// LeetCode #3513 bench -- Go: the star arm
// (the closed form in n alone: n for n <= 2,
// else 1 << bits.Len64(n), the smallest power
// of two above n) on 200000 cases whose
// lengths n are drawn from 1..=100000 from the
// LCG (seed 3513; each length combining two
// LCG outputs, since one output spans only
// 0..32767). The permutation 1..=n is implied
// by n and no array is constructed, so the
// bench measures the closed form over n
// values plus generation and the checksum
// fold, which are comparable shares.
// Generation is inside the timed region. The
// checksum folds in each answer.
package main

import (
	"fmt"
	"math/bits"
)

func uniqueXorTriplets(n int64) int64 {
	if n <= 2 {
		return n
	}
	return 1 << bits.Len64(uint64(n))
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func nextN(seed *int64) int64 {
	return 1 + (nextRandom(seed)*32768+nextRandom(seed))%100000
}

func main() {
	var seed int64 = 3513
	var check int64
	for c := 0; c < 200000; c++ {
		got := uniqueXorTriplets(nextN(&seed))
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("200000 random cases: checksum %d\n", check)
}
