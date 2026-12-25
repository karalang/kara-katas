// LeetCode #3551 bench -- Go: the
// star arm (sort (digit sum, value)
// pairs, map each value to its
// destination index, answer n minus
// the cycle count) on 200 arrays of
// n = 10000 distinct values generated
// in the loop from the LCG (seed
// 3551). Element i starts as
// (i + 1) * 90000 plus a jitter draw
// below 90000 -- disjoint ranges, so
// the values are distinct and below
// 10^9 -- and a Fisher-Yates shuffle
// driven by the same LCG permutes
// them. Generation is inside the
// timed region. The checksum folds
// in every answer as check = (check *
// 131 + got + 1) % 1000000007.

package main

import (
	"fmt"
	"sort"
)

func digitSum(x int64) int64 {
	var total int64
	for x > 0 {
		total += x % 10
		x /= 10
	}
	return total
}

func minSwaps(nums []int64) int64 {
	type pair struct {
		digitSum int64
		value    int64
	}
	pairs := make([]pair, 0, len(nums))
	for _, v := range nums {
		pairs = append(pairs,
			pair{digitSum(v), v})
	}
	sort.Slice(pairs, func(a, b int) bool {
		if pairs[a].digitSum !=
			pairs[b].digitSum {
			return pairs[a].digitSum <
				pairs[b].digitSum
		}
		return pairs[a].value <
			pairs[b].value
	})
	dest := make(map[int64]int64)
	for i, p := range pairs {
		dest[p.value] = int64(i)
	}
	visited := make([]bool, len(nums))
	var cycles int64
	for i := range nums {
		if !visited[i] {
			cycles++
			j := int64(i)
			for !visited[j] {
				visited[j] = true
				j = dest[nums[j]]
			}
		}
	}
	return int64(len(nums)) - cycles
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) %
		2147483648
	return *seed / 65536
}

func main() {
	var n int64 = 10000
	var seed int64 = 3551
	var check int64
	for c := 0; c < 200; c++ {
		nums := make([]int64, 0, n)
		for i := int64(0); i < n; i++ {
			nums = append(nums,
				(i+1)*90000+
					nextRandom(&seed)%90000)
		}
		for i := n - 1; i >= 1; i-- {
			j := nextRandom(&seed) % (i + 1)
			nums[i], nums[j] =
				nums[j], nums[i]
		}
		got := minSwaps(nums)
		check = (check*131 + got + 1) %
			1000000007
	}
	fmt.Printf("200 cases: checksum %d\n",
		check)
}
