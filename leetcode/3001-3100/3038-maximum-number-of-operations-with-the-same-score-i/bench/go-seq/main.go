// LeetCode #3038: Maximum Number of Operations With the Same Score I --
// the bench twin of score.kara: the first two elements fix the score,
// and pairs are taken from the front two at a time while each sums to
// it.
package main

import "fmt"

func maxOperations(nums []int64) int64 {
	score := nums[0] + nums[1]
	var count int64
	i := 0
	for i+1 < len(nums) && nums[i]+nums[i+1] == score {
		count++
		i += 2
	}
	return count
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, size, rounds = 50000, 100, int64(50)
	seed := int64(3038)
	cases := make([][]int64, count)
	for c := range cases {
		nums := make([]int64, 0, size)
		for len(nums) < size {
			if len(nums) >= 2 && nextRandom(&seed)%64 != 0 {
				score := nums[0] + nums[1]
				a := 1 + nextRandom(&seed)%(score-1)
				nums = append(nums, a, score-a)
			} else {
				nums = append(nums, 1+nextRandom(&seed)%1000)
			}
		}
		cases[c] = nums
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, nums := range cases {
			check = (check*31 + maxOperations(nums) + round) % 1000000007
		}
	}
	fmt.Printf("%d arrays of %d values, %d rounds: checksum %d\n", count, size, rounds, check)
}
