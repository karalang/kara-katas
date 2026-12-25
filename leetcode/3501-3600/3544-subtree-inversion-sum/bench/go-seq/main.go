// LeetCode #3544 bench -- Go: the
// star arm (memoized DFS over (node,
// since, parity)) on 12 random
// recursive trees generated in the
// loop from the LCG (seed 3544).
// Each case has n = 20000: for i >=
// 1 one draw for the parent in 0..i,
// then n values in -50000..=50000;
// the arm is asked k = 50, so its
// table is n * 51 * 2 states.
// Generation is inside the timed
// region. The checksum folds in
// every answer as check = (check *
// 131 + got + 1) % 1000000007.
package main

import "fmt"

func bestSubtree(node, parent, since, parity int64,
	adj [][]int64, nums []int64, k int64,
	memo []int64, seen []bool) int64 {
	idx := (node*(k+1)+since)*2 + parity
	if seen[idx] {
		return memo[idx]
	}
	own := nums[node]
	if parity == 1 {
		own = -own
	}
	childSince := since + 1
	if childSince > k {
		childSince = k
	}
	best := own
	for _, nb := range adj[node] {
		if nb != parent {
			best += bestSubtree(nb, node,
				childSince, parity, adj,
				nums, k, memo, seen)
		}
	}
	if since >= k {
		invSince := int64(1)
		if k < 1 {
			invSince = k
		}
		flipped := -own
		for _, nb := range adj[node] {
			if nb != parent {
				flipped += bestSubtree(nb,
					node, invSince,
					1-parity, adj, nums, k,
					memo, seen)
			}
		}
		if flipped > best {
			best = flipped
		}
	}
	memo[idx] = best
	seen[idx] = true
	return best
}

func subtreeInversionSum(edges [][2]int64,
	nums []int64, k int64) int64 {
	n := int64(len(nums))
	adj := make([][]int64, n)
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]], e[1])
		adj[e[1]] = append(adj[e[1]], e[0])
	}
	memo := make([]int64, n*(k+1)*2)
	seen := make([]bool, n*(k+1)*2)
	return bestSubtree(0, -1, k, 0, adj, nums, k,
		memo, seen)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var n int64 = 20000
	var seed int64 = 3544
	var check int64
	for c := 0; c < 12; c++ {
		var edges [][2]int64
		for i := int64(1); i < n; i++ {
			parent := nextRandom(&seed) % i
			edges = append(edges,
				[2]int64{parent, i})
		}
		var nums []int64
		for i := int64(0); i < n; i++ {
			nums = append(nums,
				nextRandom(&seed)%100001-50000)
		}
		got := subtreeInversionSum(edges, nums, 50)
		check = (check*131 + got + 1) % 1000000007
	}
	fmt.Printf("12 cases: checksum %d\n", check)
}
