// Bench for LeetCode #3613: the
// star arm on 100 cases
// generated in the loop. Each
// case is a connected graph on n
// = 2000 nodes with m = 6000
// edges drawn from the LCG
// seeded 3613 -- state = (state
// * 1103515245 + 12345) %
// 2147483648, draw = state /
// 65536 -- continuing across
// cases. First k is drawn
// uniform in 1..n. Then a random
// spanning tree: node i (from 1)
// joins a uniform earlier node.
// Then extra edges with uniform
// endpoints (self-loops and
// duplicates allowed; the star
// arm ignores self-loops) until
// there are 6000 edges. Every
// weight is 1 + (draw * 32768 +
// draw) % 1000000, two draws, so
// weights lie in 1..1000000.
// Generation is inside the timed
// region for every
// implementation. The sink folds
// every answer as check = (check
// * 131 + ans + 1) % 1000000007
// and prints "100 cases:
// checksum N".

package main

import (
	"fmt"
	"sort"
)

func starFind(parent []int64, x int64) int64 {
	for parent[x] != x {
		parent[x] = parent[parent[x]]
		x = parent[x]
	}
	return x
}

func minCost(n int64, edges [][]int64,
	k int64) int64 {
	if n <= 0 || k >= n {
		return 0
	}
	target := k
	if target < 1 {
		target = 1
	}
	var sorted [][]int64
	var maxW int64
	for _, e := range edges {
		u, v, w := e[0], e[1], e[2]
		if u >= 0 && u < n && v >= 0 &&
			v < n && u != v {
			sorted = append(sorted,
				[]int64{u, v, w})
			if w > maxW {
				maxW = w
			}
		}
	}
	sort.Slice(sorted, func(a, b int) bool {
		return sorted[a][2] < sorted[b][2]
	})
	parent := make([]int64, n)
	for i := range parent {
		parent[i] = int64(i)
	}
	size := make([]int64, n)
	for i := range size {
		size[i] = 1
	}
	comps := n
	var ans int64
	for _, e := range sorted {
		if comps <= target {
			break
		}
		ru := starFind(parent, e[0])
		rv := starFind(parent, e[1])
		if ru != rv {
			if size[ru] < size[rv] {
				parent[ru] = rv
				size[rv] += size[ru]
			} else {
				parent[rv] = ru
				size[ru] += size[rv]
			}
			comps--
			ans = e[2]
		}
	}
	if comps > target {
		return maxW
	}
	return ans
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func benchWeight(state *int64) int64 {
	hi := nextRandom(state)
	lo := nextRandom(state)
	return 1 + (hi*32768+lo)%1000000
}

func main() {
	n := int64(2000)
	m := 6000
	state := int64(3613)
	var check int64
	for c := 0; c < 100; c++ {
		k := 1 + nextRandom(&state)%n
		var edges [][]int64
		for i := int64(1); i < n; i++ {
			parent := nextRandom(&state) % i
			w := benchWeight(&state)
			edges = append(edges,
				[]int64{i, parent, w})
		}
		for len(edges) < m {
			u := nextRandom(&state) % n
			v := nextRandom(&state) % n
			w := benchWeight(&state)
			edges = append(edges,
				[]int64{u, v, w})
		}
		ans := minCost(n, edges, k)
		check = (check*131 + ans + 1) % 1000000007
	}
	fmt.Printf("100 cases: checksum %d\n", check)
}
