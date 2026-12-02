// LeetCode #2997: Minimum Number of Operations to Make Array XOR Equal
// to K -- the bench twin of flips.kara: the XOR folded with k, and each
// bit still set one flip.
package main

import (
	"fmt"
	"math/bits"
)

func minOperations(nums []int64, k int64) int64 {
	x := k
	for _, v := range nums {
		x ^= v
	}
	return int64(bits.OnesCount64(uint64(x)))
}

var seed int64 = 2997

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, rounds := 100, int64(10)
	type kase struct {
		nums []int64
		k    int64
	}
	cases := make([]kase, 0, count)
	for c := 0; c < count; c++ {
		nums := make([]int64, 100000)
		for i := range nums {
			hi := nextRandom()
			nums[i] = (hi*32768 + nextRandom()) % 1000001
		}
		hi := nextRandom()
		k := (hi*32768 + nextRandom()) % 1000001
		cases = append(cases, kase{nums, k})
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for _, cs := range cases {
			check = (check*31 + minOperations(cs.nums, cs.k) + round) % 1000000007
		}
	}
	fmt.Printf("%d lists of 100000 numbers, %d rounds: checksum %d\n", count, rounds, check)
}
