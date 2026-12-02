// LeetCode #3065 -- the bench twin of ops.kara in Go.
package main

import "fmt"

func minOperations(nums []int64, k int64) int64 {
	ops := int64(0)
	for _, v := range nums {
		if v < k {
			ops++
		}
	}
	return ops
}

var seed int64 = 3065

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size, rounds := 20000, 50, 20
	cases := make([][]int64, 0, count)
	ks := make([]int64, 0, count)
	for c := 0; c < count; c++ {
		nums := make([]int64, 0, size)
		for i := 0; i < size; i++ {
			hi := nextRandom()
			nums = append(nums, 1+(hi*32768+nextRandom())%1000000)
		}
		cases = append(cases, nums)
		ks = append(ks, 1+nextRandom()%980000)
	}
	check := int64(0)
	for round := 0; round < rounds; round++ {
		for c := 0; c < count; c++ {
			ops := minOperations(cases[c], ks[c]+int64(round)*1000)
			check = (check*31 + ops + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d arrays of %d values, %d rounds: checksum %d\n", count, size, rounds, check)
}
