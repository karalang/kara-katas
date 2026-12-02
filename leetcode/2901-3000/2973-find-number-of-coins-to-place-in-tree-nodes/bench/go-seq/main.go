// LeetCode #2973: Find Number of Coins to Place in Tree Nodes -- the bench
// twin of coins.kara: each subtree keeps its two smallest and three
// largest costs, the nodes handled in reverse breadth-first order.
package main

import (
	"fmt"
	"slices"
)

func placedCoins(edges [][]int64, cost []int64) []int64 {
	n := len(cost)
	next := make([][]int64, n)
	for _, e := range edges {
		next[e[0]] = append(next[e[0]], e[1])
		next[e[1]] = append(next[e[1]], e[0])
	}
	order := []int64{0}
	parent := make([]int64, n)
	for i := range parent {
		parent[i] = -1
	}
	for at := 0; at < len(order); at++ {
		u := order[at]
		for _, v := range next[u] {
			if v != parent[u] {
				parent[v] = u
				order = append(order, v)
			}
		}
	}
	size := make([]int64, n)
	kept := make([][]int64, n)
	coins := make([]int64, n)
	for u := 0; u < n; u++ {
		size[u] = 1
		kept[u] = []int64{cost[u]}
		coins[u] = 1
	}
	for k := len(order) - 1; k >= 0; k-- {
		u := order[k]
		mine := slices.Clone(kept[u])
		slices.Sort(mine)
		if l := len(mine); l > 5 {
			mine = []int64{mine[0], mine[1], mine[l-3], mine[l-2], mine[l-1]}
		}
		if size[u] >= 3 {
			m := len(mine)
			top := mine[m-1] * mine[m-2] * mine[m-3]
			low := mine[0] * mine[1] * mine[m-1]
			coins[u] = max(top, low, 0)
		}
		if p := parent[u]; p >= 0 {
			size[p] += size[u]
			kept[p] = append(kept[p], mine...)
		}
		kept[u] = mine
	}
	return coins
}

var seed int64 = 2973

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func tree(n int64) [][]int64 {
	edges := [][]int64{}
	for v := int64(1); v < n; v++ {
		u := nextRandom() % v
		if nextRandom()%2 == 0 {
			edges = append(edges, []int64{u, v})
		} else {
			edges = append(edges, []int64{v, u})
		}
	}
	for i := len(edges) - 1; i >= 1; i-- {
		j := nextRandom() % int64(i+1)
		edges[i], edges[j] = edges[j], edges[i]
	}
	return edges
}

func fold(coins []int64) int64 {
	check := int64(0)
	for _, c := range coins {
		check = (check*31 + c%1000000007 + 1000000007) % 1000000007
	}
	return check
}

func main() {
	count, n, rounds := 20, int64(20000), int64(10)
	type tc struct {
		edges [][]int64
		cost  []int64
	}
	cases := []tc{}
	for c := 0; c < count; c++ {
		edges := tree(n)
		cost := make([]int64, n)
		for i := range cost {
			cost[i] = nextRandom()%20001 - 10000
		}
		cases = append(cases, tc{edges, cost})
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for _, t := range cases {
			check = (check*31 + fold(placedCoins(t.edges, t.cost)) + round) % 1000000007
		}
	}
	fmt.Printf("%d trees of %d nodes, %d rounds: checksum %d\n", count, n, rounds, check)
}
