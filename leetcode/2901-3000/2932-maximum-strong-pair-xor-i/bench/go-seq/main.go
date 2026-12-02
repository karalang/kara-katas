// LeetCode #2932: Maximum Strong Pair XOR I -- the bench's Go mirror
// (see ../xor.kara).
package main

import "fmt"

var seed int64 = 2932

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func maximumStrongPairXor(nums []int64) int64 {
	var best int64
	for _, x := range nums {
		for _, y := range nums {
			d := x - y
			if d < 0 {
				d = -d
			}
			if d <= min(x, y) {
				best = max(best, x^y)
			}
		}
	}
	return best
}

func main() {
	const count, rounds = 4000, 12
	arrays := make([][]int64, count)
	for c := range arrays {
		nums := make([]int64, 50)
		for i := range nums {
			nums[i] = 1 + nextRandom()%100
		}
		arrays[c] = nums
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, nums := range arrays {
			check = (check*31 + maximumStrongPairXor(nums) + round) % 1000000007
		}
	}
	fmt.Printf("%d arrays of 50, %d rounds: checksum %d\n", count, rounds, check)
}
