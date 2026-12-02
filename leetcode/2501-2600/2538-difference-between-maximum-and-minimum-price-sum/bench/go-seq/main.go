// LeetCode #2538 bench, Go: the ★ arm (one pass up a breadth-first order,
// each node's dearest path down with and without the far end) over 20
// random trees of 100000 nodes, 10 passes.
package main

import "fmt"

var seed int64 = 2538

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wideRandom() int64 {
	a := nextRandom()
	return a*32768 + nextRandom()
}

func maxOutput(n int, edges [][2]int64, price []int64) int64 {
	adj := make([][]int64, n)
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]], e[1])
		adj[e[1]] = append(adj[e[1]], e[0])
	}
	order := []int64{0}
	parent := make([]int64, n)
	for v := range parent {
		parent[v] = -1
	}
	for i := 0; i < len(order); i++ {
		v := order[i]
		for _, c := range adj[v] {
			if c != parent[v] {
				parent[c] = v
				order = append(order, c)
			}
		}
	}
	withEnd := make([]int64, n)
	withoutEnd := make([]int64, n)
	var best int64
	for i := len(order) - 1; i >= 0; i-- {
		v := order[i]
		withV := price[v]
		var withoutV int64
		for _, c := range adj[v] {
			if c == parent[v] {
				continue
			}
			best = max(best, withV+withoutEnd[c], withoutV+withEnd[c])
			withV = max(withV, withEnd[c]+price[v])
			withoutV = max(withoutV, withoutEnd[c]+price[v])
		}
		withEnd[v] = withV
		withoutEnd[v] = withoutV
	}
	return best
}

func main() {
	edges := make([][][2]int64, 20)
	prices := make([][]int64, 20)
	for c := range edges {
		edges[c] = make([][2]int64, 0, 99999)
		for i := int64(1); i < 100000; i++ {
			p := wideRandom() % i
			if nextRandom()%2 == 0 {
				edges[c] = append(edges[c], [2]int64{p, i})
			} else {
				edges[c] = append(edges[c], [2]int64{i, p})
			}
		}
		prices[c] = make([]int64, 100000)
		for i := range prices[c] {
			prices[c][i] = wideRandom()%100000 + 1
		}
	}
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		start := check % 20
		for i := int64(0); i < 20; i++ {
			c := (start + i) % 20
			check = (check*131 + maxOutput(100000, edges[c], prices[c]) + pass) % 1000000007
		}
	}
	fmt.Printf("10 passes over 20 trees of 100000 nodes: checksum %d\n", check)
}
