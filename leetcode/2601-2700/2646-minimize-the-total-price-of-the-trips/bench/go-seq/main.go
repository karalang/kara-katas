// LeetCode #2646: Minimize the Total Price of the Trips -- the ★ arm in
// Go, benched: each trip's path counted by a depth-first search that
// reports whether it reached the end, the cheapest cost of every subtree
// with its root at full price or halved, and the same workload as
// price.kara.
package main

import "fmt"

var seed int64 = 2646

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func walk(adj [][]int, v, parent, end int, count []int64) bool {
	if v == end {
		count[v]++
		return true
	}
	for _, u := range adj[v] {
		if u != parent && walk(adj, u, v, end, count) {
			count[v]++
			return true
		}
	}
	return false
}

func cheapest(adj [][]int, v, parent int, cost []int64) (int64, int64) {
	full := cost[v]
	half := cost[v] / 2
	for _, u := range adj[v] {
		if u != parent {
			f, h := cheapest(adj, u, v, cost)
			full += min(f, h)
			half += f
		}
	}
	return full, half
}

func minimumTotalPrice(n int, edges [][2]int, price []int64, trips [][2]int) int64 {
	adj := make([][]int, n)
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]], e[1])
		adj[e[1]] = append(adj[e[1]], e[0])
	}
	count := make([]int64, n)
	for _, t := range trips {
		walk(adj, t[0], -1, t[1], count)
	}
	cost := make([]int64, n)
	for v := range cost {
		cost[v] = count[v] * price[v]
	}
	full, half := cheapest(adj, 0, -1, cost)
	return min(full, half)
}

func main() {
	const n = 5000
	edges := make([][2]int, 0, n-1)
	for v := 1; v < n; v++ {
		hi := nextRandom()
		edges = append(edges, [2]int{int((hi*32768 + nextRandom()) % int64(v)), v})
	}
	price := make([]int64, n)
	for v := range price {
		price[v] = 2 * (nextRandom()%500 + 1)
	}
	var check int64
	for pass := int64(0); pass < 200; pass++ {
		for k := 0; k < 10; k++ {
			v := nextRandom() % n
			price[v] = 2 * (nextRandom()%500 + 1)
		}
		trips := make([][2]int, 100)
		for t := range trips {
			a := int(nextRandom() % n)
			trips[t] = [2]int{a, int(nextRandom() % n)}
		}
		check = (check*1009 + minimumTotalPrice(n, edges, price, trips) + pass) % 1000000007
	}
	fmt.Printf("200 passes over a tree of 5000 nodes: checksum %d\n", check)
}
