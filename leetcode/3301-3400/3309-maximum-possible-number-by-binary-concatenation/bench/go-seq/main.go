// LeetCode #3309 -- the bench, in Go, the same as number.kara: each of the
// six orders of the three numbers joined by shifting left by the next
// one's bit length and or-ing it in, and the largest kept.
package main

import (
	"fmt"
	"math/bits"
)

func bitLength(x int64) int64 {
	return int64(bits.Len64(uint64(x)))
}

func join(a, b int64) int64 {
	return (a << bitLength(b)) | b
}

func maxGoodNumber(nums []int64) int64 {
	var best int64
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			for k := 0; k < 3; k++ {
				if i != j && j != k && i != k {
					best = max(best, join(join(nums[i], nums[j]), nums[k]))
				}
			}
		}
	}
	return best
}

func main() {
	// every triple of values from 1 to 115, in order
	var total, check int64
	for a := int64(1); a <= 115; a++ {
		for b := int64(1); b <= 115; b++ {
			for c := int64(1); c <= 115; c++ {
				best := maxGoodNumber([]int64{a, b, c})
				total += best
				check = (check*31 + best) % 1000000007
			}
		}
	}
	fmt.Printf("every triple up to 115: sum %d, checksum %d\n", total, check)
}
