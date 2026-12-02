// LeetCode #2926: Maximum Balanced Subsequence Sum -- the bench's Go
// mirror (see ../balanced.kara).
package main

import (
	"fmt"
	"sort"
)

var seed int64 = 2926

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func maxBalancedSubsequenceSum(nums []int64) int64 {
	n := len(nums)
	largest := nums[0]
	for _, x := range nums {
		largest = max(largest, x)
	}
	if largest <= 0 {
		return largest
	}
	keys := make([]int64, n)
	for i, x := range nums {
		keys[i] = x - int64(i)
	}
	sorted := append([]int64(nil), keys...)
	sort.Slice(sorted, func(a, b int) bool { return sorted[a] < sorted[b] })
	m := 0
	for _, k := range sorted {
		if m == 0 || sorted[m-1] != k {
			sorted[m] = k
			m++
		}
	}
	sorted = sorted[:m]
	tree := make([]int64, m+1)
	var best int64
	for i := 0; i < n; i++ {
		if nums[i] <= 0 {
			continue
		}
		rank := sort.Search(m, func(j int) bool { return sorted[j] > keys[i] })
		var before int64
		for r := rank; r > 0; r -= r & -r {
			before = max(before, tree[r])
		}
		here := nums[i] + before
		best = max(best, here)
		for w := rank; w <= m; w += w & -w {
			tree[w] = max(tree[w], here)
		}
	}
	return best
}

func main() {
	const count, rounds, n = 30, 3, 100000
	tops := []int64{1000, 1000000000}
	cases := make([][]int64, count)
	for c := 0; c < count; c++ {
		top, slope := tops[c%2], int64(c%3)
		nums := make([]int64, n)
		for i := range nums {
			hi := nextRandom()
			x := (hi*32768+nextRandom())%(2*top+1) - top
			nums[i] = min(x+slope*int64(i), 1000000000)
		}
		cases[c] = nums
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, nums := range cases {
			best := maxBalancedSubsequenceSum(nums)
			check = (check*31 + best%1000000007 + 1000000007 + round) % 1000000007
		}
	}
	fmt.Printf("%d arrays of %d, %d rounds: checksum %d\n", count, n, rounds, check)
}
