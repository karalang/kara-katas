// LeetCode #2920: Maximum Points After Collecting Coins From All Nodes
// -- the bench's Go mirror (see ../points.kara).
package main

import "fmt"

const levels = 15

var seed int64 = 2920

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func maximumPoints(edges [][2]int64, coins []int64, k int64) int64 {
	n := len(coins)
	adj := make([][]int64, n)
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]], e[1])
		adj[e[1]] = append(adj[e[1]], e[0])
	}
	parent := make([]int64, n)
	for i := range parent {
		parent[i] = -1
	}
	order := []int64{0}
	for i := 0; i < len(order); i++ {
		v := order[i]
		for _, u := range adj[v] {
			if u != parent[v] {
				parent[u] = v
				order = append(order, u)
			}
		}
	}
	best := make([][levels]int64, n)
	for i := len(order) - 1; i >= 0; i-- {
		v := order[i]
		for j := 0; j < levels; j++ {
			next := min(j+1, levels-1)
			take := (coins[v] >> j) - k
			halve := coins[v] >> (j + 1)
			for _, u := range adj[v] {
				if u != parent[v] {
					take += best[u][j]
					halve += best[u][next]
				}
			}
			best[v][j] = max(take, halve)
		}
	}
	return best[0][0]
}

func main() {
	const count, rounds, n = 6, 2, 100000
	reaches := []int64{1, 3, 100000}
	type tree struct {
		edges [][2]int64
		coins []int64
		k     int64
	}
	cases := make([]tree, count)
	for c := 0; c < count; c++ {
		edges := make([][2]int64, 0, n-1)
		for i := int64(1); i < n; i++ {
			parent := i - 1 - nextRandom()%min(i, reaches[c%3])
			edges = append(edges, [2]int64{parent, i})
		}
		coins := make([]int64, n)
		for i := range coins {
			coins[i] = nextRandom() % 10001
		}
		cases[c] = tree{edges, coins, nextRandom() % 10001}
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, t := range cases {
			check = (check*31 + maximumPoints(t.edges, t.coins, t.k) + round) % 1000000007
		}
	}
	fmt.Printf("%d trees of %d, %d rounds: checksum %d\n", count, n, rounds, check)
}
