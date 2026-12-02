// LeetCode #2547 bench, Go: the ★ arm (the last subarray grown leftwards
// from each end, its trimmed length kept as it grows) over 20 arrays of
// 1000 values, 10 passes.
package main

import (
	"fmt"
	"math"
)

var seed int64 = 2547

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func minCost(nums []int64, k int64) int64 {
	n := len(nums)
	best := make([]int64, n+1)
	for end := 1; end <= n; end++ {
		seen := make([]int64, n)
		var trimmed int64
		least := int64(math.MaxInt64)
		for start := end - 1; start >= 0; start-- {
			v := nums[start]
			seen[v]++
			if seen[v] == 2 {
				trimmed += 2
			} else if seen[v] > 2 {
				trimmed++
			}
			if c := best[start] + k + trimmed; c < least {
				least = c
			}
		}
		best[end] = least
	}
	return best[n]
}

func main() {
	arrays := make([][]int64, 20)
	for a := range arrays {
		arrays[a] = make([]int64, 1000)
		for i := range arrays[a] {
			arrays[a][i] = nextRandom() % 200
		}
	}
	n := int64(len(arrays))
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		start := check % n
		k := pass*3 + 1
		for i := int64(0); i < n; i++ {
			a := minCost(arrays[(start+i)%n], k)
			check = (check*31 + a + pass) % 1000000007
		}
	}
	fmt.Printf("10 passes over 20 arrays of 1000 values: checksum %d\n", check)
}
