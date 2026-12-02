// LeetCode #2908: Minimum Sum of Mountain Triplets I -- the bench's Go
// mirror (see ../mountain.kara).
package main

import "fmt"

var seed int64 = 2908

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func minimumSum(nums []int64) int64 {
	n := len(nums)
	var best int64 = -1
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			for k := j + 1; k < n; k++ {
				if nums[i] < nums[j] && nums[k] < nums[j] {
					sum := nums[i] + nums[j] + nums[k]
					if best < 0 || sum < best {
						best = sum
					}
				}
			}
		}
	}
	return best
}

func main() {
	const count, rounds, n = 5000, 2, 50
	cases := make([][]int64, 0, count)
	for c := 0; c < count; c++ {
		top := 1 + nextRandom()%50
		nums := make([]int64, n)
		for i := range nums {
			nums[i] = 1 + nextRandom()%top
		}
		cases = append(cases, nums)
	}
	var total, check int64
	for round := int64(0); round < rounds; round++ {
		for _, nums := range cases {
			best := minimumSum(nums)
			total += best
			check = (check*31 + best + 1 + round) % 1000000007
		}
	}
	fmt.Printf("%d cases of %d, %d rounds: sums total %d, checksum %d\n", count, n, rounds, total, check)
}
