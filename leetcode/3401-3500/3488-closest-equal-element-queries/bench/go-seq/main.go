// LeetCode #3488 bench -- Go: the star arm (group the
// indices of each value in a map, binary-search the
// queried index inside its group, take the nearer group
// neighbour on the circle) on 50 random instances of
// n = 10000 values in 1..1000 with 10000 queries, from
// the LCG (seed 3488). Generation is inside the timed
// region. The checksum folds in each answer element.
package main

import (
	"fmt"
	"sort"
)

func solveQueries(nums []int64, queries []int64) []int64 {
	n := int64(len(nums))
	positions := make(map[int64][]int64)
	for i, v := range nums {
		positions[v] = append(positions[v], int64(i))
	}
	ans := make([]int64, 0, len(queries))
	for _, q := range queries {
		group := positions[nums[q]]
		if len(group) == 1 {
			ans = append(ans, -1)
		} else {
			at := sort.Search(len(group), func(i int) bool { return group[i] >= q })
			prev := group[(at+len(group)-1)%len(group)]
			next := group[(at+1)%len(group)]
			left := (q - prev + n) % n
			right := (next - q + n) % n
			if left < right {
				ans = append(ans, left)
			} else {
				ans = append(ans, right)
			}
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3488
	var check int64
	for c := 0; c < 50; c++ {
		nums := make([]int64, 0, 10000)
		for i := 0; i < 10000; i++ {
			nums = append(nums, 1+nextRandom(&seed)%1000)
		}
		queries := make([]int64, 0, 10000)
		for i := 0; i < 10000; i++ {
			queries = append(queries, nextRandom(&seed)%10000)
		}
		for _, x := range solveQueries(nums, queries) {
			check = (check*131 + x) % 1000000007
		}
	}
	fmt.Printf("50 random cases: checksum %d\n", check)
}
