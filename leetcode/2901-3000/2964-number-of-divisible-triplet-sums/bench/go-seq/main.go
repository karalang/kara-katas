// LeetCode #2964: Number of Divisible Triplet Sums -- Go mirror of
// triplets.kara (★): the middle index fixed in turn, the remainders
// before it counted in a map, and each k after it looking up the
// remainder an i needs.
package main

import "fmt"

func divisibleTripletCount(nums []int64, d int64) int64 {
	n := len(nums)
	before := make(map[int64]int64)
	var count int64
	for j := 0; j < n; j++ {
		for k := j + 1; k < n; k++ {
			count += before[(d-(nums[j]+nums[k])%d)%d]
		}
		before[nums[j]%d]++
	}
	return count
}

var seed int64 = 2964

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 20, 3
	cases := make([][]int64, count)
	ds := make([]int64, count)
	for c := 0; c < count; c++ {
		cases[c] = make([]int64, 1000)
		for i := range cases[c] {
			hi := nextRandom()
			cases[c][i] = 1 + (hi*32768+nextRandom())%1000000000
		}
		ds[c] = 1 + nextRandom()%100
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := 0; c < count; c++ {
			check = (check*31 + divisibleTripletCount(cases[c], ds[c]) + round) % 1000000007
		}
	}
	fmt.Printf("%d arrays of 1000 numbers, %d rounds: checksum %d\n", count, rounds, check)
}
