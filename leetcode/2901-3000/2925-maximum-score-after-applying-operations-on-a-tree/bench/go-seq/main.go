// LeetCode #2925: Maximum Score After Applying Operations on a Tree --
// the bench's Go mirror (see ../score.kara).
package main

import "fmt"

var seed int64 = 2925

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func maximumScoreAfterOperations(edges [][2]int64, values []int64) int64 {
	n := len(values)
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
	keep := make([]int64, n)
	for i := len(order) - 1; i >= 0; i-- {
		v := order[i]
		var below int64
		leaf := true
		for _, u := range adj[v] {
			if u != parent[v] {
				below += keep[u]
				leaf = false
			}
		}
		if leaf {
			keep[v] = values[v]
		} else {
			keep[v] = min(values[v], below)
		}
	}
	var total int64
	for _, x := range values {
		total += x
	}
	return total - keep[0]
}

func main() {
	const count, rounds, n = 90, 3, 20000
	reaches := []int64{1, 3, 100000}
	type tree struct {
		edges  [][2]int64
		values []int64
	}
	cases := make([]tree, count)
	for c := 0; c < count; c++ {
		edges := make([][2]int64, 0, n-1)
		for i := int64(1); i < n; i++ {
			parent := i - 1 - nextRandom()%min(i, reaches[c%3])
			edges = append(edges, [2]int64{parent, i})
		}
		values := make([]int64, n)
		for i := range values {
			hi := nextRandom()
			values[i] = 1 + (hi*32768+nextRandom())%1000000000
		}
		cases[c] = tree{edges, values}
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, t := range cases {
			check = (check*31 + maximumScoreAfterOperations(t.edges, t.values) + round) % 1000000007
		}
	}
	fmt.Printf("%d trees of %d, %d rounds: checksum %d\n", count, n, rounds, check)
}
