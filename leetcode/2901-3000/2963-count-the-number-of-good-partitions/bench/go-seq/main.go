// LeetCode #2963: Count the Number of Good Partitions -- Go mirror of
// good.kara (★): each number's last place in a map, then one scan that
// closes a block where it reaches the furthest last place.
package main

import "fmt"

const P = 1000000007

func numberOfGoodPartitions(nums []int64) int64 {
	last := make(map[int64]int)
	for i, x := range nums {
		last[x] = i
	}
	reach, ways := 0, int64(1)
	for i, x := range nums {
		if last[x] > reach {
			reach = last[x]
		}
		if i == reach && i+1 < len(nums) {
			ways = ways * 2 % P
		}
	}
	return ways
}

var seed int64 = 2963

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 2000, 5
	cases := make([][]int64, count)
	for c := range cases {
		cases[c] = make([]int64, 1000)
		for i := range cases[c] {
			cases[c][i] = 1 + int64(i)/10*10 + nextRandom()%12
		}
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, nums := range cases {
			check = (check*31 + numberOfGoodPartitions(nums) + round) % 1000000007
		}
	}
	fmt.Printf("%d arrays of 1000 numbers, %d rounds: checksum %d\n", count, rounds, check)
}
