// LeetCode #2593: Find Score of an Array After Marking All Elements --
// the ★ arm in Go, benched: the same indices sorted by (value, index), the
// same marks, and the same workload as score.kara.
package main

import (
	"fmt"
	"sort"
)

func findScore(nums []int64) int64 {
	n := len(nums)
	order := make([]int, n)
	for i := range order {
		order[i] = i
	}
	sort.Slice(order, func(a, b int) bool {
		i, j := order[a], order[b]
		if nums[i] != nums[j] {
			return nums[i] < nums[j]
		}
		return i < j
	})
	marked := make([]bool, n+2)
	var score int64
	for _, i := range order {
		if !marked[i+1] {
			score += nums[i]
			marked[i], marked[i+1], marked[i+2] = true, true, true
		}
	}
	return score
}

var seed int64 = 2593

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wide() int64 {
	hi := nextRandom()
	return hi*32768 + nextRandom()
}

func randomValue() int64 {
	return wide()%1000000 + 1
}

func main() {
	arrays := make([][]int64, 4)
	for a := range arrays {
		arrays[a] = make([]int64, 100000)
		for i := range arrays[a] {
			arrays[a][i] = randomValue()
		}
	}
	count := int64(len(arrays))
	var check int64
	for pass := int64(0); pass < 30; pass++ {
		for a := range arrays {
			at := wide() % 100000
			arrays[a][at] = randomValue()
		}
		start := check % count
		for i := int64(0); i < count; i++ {
			check = (check*31 + findScore(arrays[(start+i)%count]) + pass) % 1000000007
		}
	}
	fmt.Printf("30 passes over 4 arrays of 100000 values: checksum %d\n", check)
}
