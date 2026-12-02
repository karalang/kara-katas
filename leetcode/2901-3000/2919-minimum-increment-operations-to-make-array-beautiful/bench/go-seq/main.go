// LeetCode #2919: Minimum Increment Operations to Make Array Beautiful
// -- the bench's Go mirror (see ../increments.kara).
package main

import "fmt"

var seed int64 = 2919

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func draw() int64 {
	hi := nextRandom()
	return (hi*32768 + nextRandom()) % 1000000001
}

func minIncrementOperations(nums []int64, k int64) int64 {
	var a, b, c int64
	for _, x := range nums {
		next := max(k-x, 0) + min(a, b, c)
		a, b, c = b, c, next
	}
	return min(a, b, c)
}

func main() {
	const count, rounds, n = 60, 10, 100000
	nums := make([][]int64, count)
	ks := make([]int64, count)
	for c := range nums {
		nums[c] = make([]int64, n)
		for i := range nums[c] {
			nums[c][i] = draw()
		}
		ks[c] = draw()
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := range nums {
			check = (check*31 + minIncrementOperations(nums[c], ks[c]) + round) % 1000000007
		}
	}
	fmt.Printf("%d arrays of %d, %d rounds: checksum %d\n", count, n, rounds, check)
}
