// LeetCode #2608: Shortest Cycle in a Graph -- the ★ arm in Go, benched:
// the same breadth-first search from every vertex, and the same workload
// as cycle.kara.
package main

import "fmt"

func findShortestCycle(n int64, edges [][2]int64) int64 {
	adj := make([][]int64, n)
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]], e[1])
		adj[e[1]] = append(adj[e[1]], e[0])
	}
	best := n + 1
	dist := make([]int64, n)
	parent := make([]int64, n)
	queue := make([]int64, 0, n)
	for start := int64(0); start < n; start++ {
		for i := range dist {
			dist[i] = -1
			parent[i] = -1
		}
		queue = queue[:0]
		dist[start] = 0
		queue = append(queue, start)
		for head := 0; head < len(queue); head++ {
			u := queue[head]
			for _, v := range adj[u] {
				if dist[v] < 0 {
					dist[v] = dist[u] + 1
					parent[v] = u
					queue = append(queue, v)
				} else if v != parent[u] {
					if c := dist[u] + dist[v] + 1; c < best {
						best = c
					}
				}
			}
		}
	}
	if best > n {
		return -1
	}
	return best
}

var seed int64 = 2608

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func freshEdge(n int64, has []bool) [2]int64 {
	for {
		u := nextRandom() % n
		v := nextRandom() % n
		if u != v && !has[u*n+v] {
			has[u*n+v] = true
			has[v*n+u] = true
			return [2]int64{u, v}
		}
	}
}

func main() {
	var n int64 = 1000
	has := make([]bool, n*n)
	edges := make([][2]int64, 1000)
	for i := range edges {
		edges[i] = freshEdge(n, has)
	}
	var check int64
	for pass := int64(0); pass < 20; pass++ {
		for r := 0; r < 5; r++ {
			i := nextRandom() % 1000
			u, v := edges[i][0], edges[i][1]
			has[u*n+v] = false
			has[v*n+u] = false
			edges[i] = freshEdge(n, has)
		}
		check = (check*31 + findShortestCycle(n, edges) + 1 + pass) % 1000000007
	}
	fmt.Printf("20 passes over 1000 vertices and 1000 edges: checksum %d\n", check)
}
