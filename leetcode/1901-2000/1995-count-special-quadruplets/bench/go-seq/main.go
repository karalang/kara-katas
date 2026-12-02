// LeetCode #1995: Count Special Quadruplets -- bench, the ★ arm in Go
package main

import "fmt"

func countQuadruplets(nums []int64) int64 {
	n := len(nums)
	gaps := make([]int64, 101)
	var total int64
	for b := n - 3; b >= 1; b-- {
		c := b + 1
		for d := c + 1; d < n; d++ {
			gap := nums[d] - nums[c]
			if gap > 0 {
				gaps[gap]++
			}
		}
		for a := 0; a < b; a++ {
			sum := nums[a] + nums[b]
			if sum <= 100 {
				total += gaps[sum]
			}
		}
	}
	return total
}

var seed int64 = 1995

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	lists := make([][]int64, 10)
	for t := range lists {
		lists[t] = make([]int64, 50)
		for i := range lists[t] {
			lists[t][i] = 1 + nextRandom()%30
		}
	}
	var check int64
	for r := 0; r < 30000; r++ {
		check = (check*31 + countQuadruplets(lists[check%10])) % 1000000007
	}
	fmt.Printf("30000 calls: checksum %d\n", check)
}
