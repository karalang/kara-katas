// LeetCode #2505 bench -- Go: the star arm (set-bit counts
// with pair carries) on 100 random cases from the LCG:
// 1..32768 elements each, values 0..1000000000 built from two
// LCG draws (the high draw shifted up 15 bits, OR the low
// draw, modulo 1000000001).
package main

import (
	"fmt"
	"math/bits"
)

func subsequenceSumOr(nums []int64) int64 {
	var counts [64]int64
	for _, x := range nums {
		v := x
		for v != 0 {
			counts[bits.TrailingZeros64(uint64(v))]++
			v &= v - 1
		}
	}
	var ans int64
	for bit := 0; bit < 63; bit++ {
		if counts[bit] > 0 {
			ans |= 1 << bit
		}
		counts[bit+1] += counts[bit] / 2
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2505
	var check int64
	for c := 0; c < 100; c++ {
		n := 1 + nextRandom(&seed)%32768
		var nums []int64
		for i := int64(0); i < n; i++ {
			hi := nextRandom(&seed)
			lo := nextRandom(&seed)
			nums = append(nums, ((hi<<15)|lo)%1000000001)
		}
		got := subsequenceSumOr(nums)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("100 random cases: checksum %d\n", check)
}
