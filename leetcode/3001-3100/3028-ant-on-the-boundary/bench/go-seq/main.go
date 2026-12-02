// LeetCode #3028: Ant on the Boundary -- the bench twin of ant.kara:
// the ant's place kept as a running sum, and a return counted whenever
// a whole move ends on the boundary.
package main

import "fmt"

func returnToBoundaryCount(nums []int64) int64 {
	var place, returns int64
	for _, step := range nums {
		place += step
		if place == 0 {
			returns++
		}
	}
	return returns
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, n, rounds = 100000, 100, int64(20)
	seed := int64(3028)
	cases := make([][]int64, count)
	for c := range cases {
		cases[c] = make([]int64, n)
		for i := range cases[c] {
			step := 1 + nextRandom(&seed)%3
			if nextRandom(&seed)%2 == 0 {
				cases[c][i] = step
			} else {
				cases[c][i] = -step
			}
		}
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, nums := range cases {
			check = (check*31 + returnToBoundaryCount(nums) + round) % 1000000007
		}
	}
	fmt.Printf("%d walks of %d steps, %d rounds: checksum %d\n", count, n, rounds, check)
}
