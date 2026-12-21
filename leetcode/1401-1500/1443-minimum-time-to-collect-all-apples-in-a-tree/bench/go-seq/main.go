// LeetCode #1443 bench -- Go: recursive DFS, same workload.
package main

import "fmt"

func dfs(node, parent int, adj [][]int, hasApple []bool) int64 {
	var total int64
	for _, next := range adj[node] {
		if next != parent {
			total += dfs(next, node, adj, hasApple)
		}
	}
	if node != 0 && (total > 0 || hasApple[node]) {
		return total + 2
	}
	return total
}

func minTime(n int, edges [][2]int, hasApple []bool) int64 {
	adj := make([][]int, n)
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]], e[1])
		adj[e[1]] = append(adj[e[1]], e[0])
	}
	return dfs(0, -1, adj, hasApple)
}

func main() {
	seed := int64(1443)
	check := int64(0)
	edges := make([][2]int, 0, 99999)
	for i := 1; i < 100000; i++ {
		edges = append(edges, [2]int{(i - 1) / 2, i})
	}
	for round := 0; round < 50; round++ {
		apples := make([]bool, 100000)
		for i := range apples {
			seed = (seed*1103515245 + 12345) % 2147483648
			apples[i] = (seed/65536)%7 == 0
		}
		check = (check*131 + minTime(100000, edges, apples)) % 1000000007
	}
	fmt.Printf("50 rounds of 100000 nodes: checksum %d\n", check)
}
