// LeetCode #3562 bench -- Go: the
// star arm (recursive tree DP with
// knapsack profile merging: each
// employee returns full-price and
// discounted budget profiles, children
// merged from the matching row) on 48
// cases at n = 160, budget = 80,
// generated in the loop from the LCG
// (seed 3562): each employee i >= 2
// draws a boss in 1..i (a random
// recursive tree), then present and
// future are drawn in 1..=50.
// Generation is inside the timed
// region. The checksum folds in every
// answer as check = (check * 131 +
// got % 1000000007 + 1) % 1000000007.

package main

import "fmt"

func mergeProfiles(a, b []int64,
	budget int64) []int64 {
	merged := make([]int64, budget+1)
	for total := int64(0); total <= budget; total++ {
		best := a[total] + b[0]
		for split := int64(1); split <= total; split++ {
			if cand := a[total-split] + b[split]; cand > best {
				best = cand
			}
		}
		merged[total] = best
	}
	return merged
}

func subtreeProfiles(u int64,
	children [][]int64, present, future []int64,
	budget int64) ([]int64, []int64) {
	skip := make([]int64, budget+1)
	buyChildren := make([]int64, budget+1)
	for _, v := range children[u] {
		childFull, childDiscounted :=
			subtreeProfiles(v, children,
				present, future, budget)
		skip = mergeProfiles(skip, childFull,
			budget)
		buyChildren = mergeProfiles(
			buyChildren, childDiscounted,
			budget)
	}
	full := make([]int64, budget+1)
	discounted := make([]int64, budget+1)
	half := present[u] / 2
	for b := int64(0); b <= budget; b++ {
		full[b] = skip[b]
		if b >= present[u] {
			if cand := buyChildren[b-present[u]] +
				future[u] - present[u]; cand > full[b] {
				full[b] = cand
			}
		}
		discounted[b] = skip[b]
		if b >= half {
			if cand := buyChildren[b-half] +
				future[u] - half; cand > discounted[b] {
				discounted[b] = cand
			}
		}
	}
	return full, discounted
}

func maxProfit(n int64, present, future []int64,
	hierarchy [][]int64, budget int64) int64 {
	children := make([][]int64, n)
	for _, e := range hierarchy {
		children[e[0]-1] = append(
			children[e[0]-1], e[1]-1)
	}
	root, _ := subtreeProfiles(0, children,
		present, future, budget)
	return root[budget]
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) %
		2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3562
	var check int64
	for c := 0; c < 48; c++ {
		var n int64 = 160
		var hierarchy [][]int64
		for i := int64(2); i <= n; i++ {
			boss := 1 + nextRandom(&seed)%(i-1)
			hierarchy = append(hierarchy,
				[]int64{boss, i})
		}
		var present []int64
		for i := int64(0); i < n; i++ {
			present = append(present,
				1+nextRandom(&seed)%50)
		}
		var future []int64
		for i := int64(0); i < n; i++ {
			future = append(future,
				1+nextRandom(&seed)%50)
		}
		got := maxProfit(n, present, future,
			hierarchy, 80)
		check = (check*131 + got%1000000007 + 1) %
			1000000007
	}
	fmt.Printf("48 cases: checksum %d\n", check)
}
