// LeetCode #3068 -- the bench twin of xor.kara in Go.
package main

import (
	"fmt"
	"math"
)

func maximumValueSum(nums []int64, k int64, _ [][2]int64) int64 {
	sum, taken := int64(0), 0
	least := int64(math.MaxInt64)
	for _, v := range nums {
		gain := (v ^ k) - v
		sum += v
		if gain > 0 {
			sum += gain
			taken++
		}
		if gain < 0 {
			gain = -gain
		}
		if gain < least {
			least = gain
		}
	}
	if taken%2 == 0 {
		return sum
	}
	return sum - least
}

var seed int64 = 3068

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size, rounds := 100, 20000, 10
	cases := make([][]int64, 0, count)
	trees := make([][][2]int64, 0, count)
	for c := 0; c < count; c++ {
		nums := make([]int64, 0, size)
		for i := 0; i < size; i++ {
			hi := nextRandom()
			nums = append(nums, (hi*32768+nextRandom())%1000000001)
		}
		cases = append(cases, nums)
		edges := make([][2]int64, 0, size-1)
		for v := int64(1); v < int64(size); v++ {
			edges = append(edges, [2]int64{nextRandom() % v, v})
		}
		trees = append(trees, edges)
	}
	check := int64(0)
	for round := 0; round < rounds; round++ {
		for c := 0; c < count; c++ {
			best := maximumValueSum(cases[c], 1+(int64(round)*99991+int64(c)*7919)%1000000000, trees[c])
			check = (check*31 + best%1000000007) % 1000000007
		}
	}
	fmt.Printf("%d trees of %d nodes, %d rounds: checksum %d\n", count, size, rounds, check)
}
