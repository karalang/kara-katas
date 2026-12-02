// LeetCode #3108 bench -- the ★ arm: union-find with path
// halving joins the components and keeps each root's AND of its edges;
// nodes apart answer -1.
package main

import "fmt"

func find(parent []int, x int) int {
	for parent[x] != x {
		parent[x] = parent[parent[x]]
		x = parent[x]
	}
	return x
}

func minimumCost(n int, edges [][3]int64, query [][2]int) []int64 {
	parent := make([]int, n)
	cost := make([]int64, n)
	for i := range parent {
		parent[i] = i
		cost[i] = -1
	}
	for _, e := range edges {
		a := find(parent, int(e[0]))
		b := find(parent, int(e[1]))
		joined := cost[a] & cost[b] & e[2]
		parent[a] = b
		cost[b] = joined
	}
	answers := make([]int64, len(query))
	for i, q := range query {
		if q[0] == q[1] {
			answers[i] = 0
			continue
		}
		a := find(parent, q[0])
		b := find(parent, q[1])
		if a == b {
			answers[i] = cost[a]
		} else {
			answers[i] = -1
		}
	}
	return answers
}

var seed int64 = 3108

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func otherPair(n int64) [2]int {
	s := nextRandom() % n
	t := (s + 1 + nextRandom()%(n-1)) % n
	return [2]int{int(s), int(t)}
}

func main() {
	count, n, m, q := 10, 100000, 60000, 200000
	type graph struct {
		edges [][3]int64
		query [][2]int
	}
	cases := make([]graph, 0, count)
	for c := 0; c < count; c++ {
		// each weight all 30 low bits but one
		edges := make([][3]int64, m)
		for i := range edges {
			pair := otherPair(int64(n))
			edges[i] = [3]int64{int64(pair[0]), int64(pair[1]), 1073741823 - (int64(1) << (nextRandom() % 30))}
		}
		query := make([][2]int, q)
		for i := range query {
			query[i] = otherPair(int64(n))
		}
		cases = append(cases, graph{edges, query})
	}
	check := int64(0)
	for _, g := range cases {
		for _, a := range minimumCost(n, g.edges, g.query) {
			check = (check*31 + a + 1) % 1000000007
		}
	}
	fmt.Printf("%d graphs of %d nodes, %d edges, %d queries: checksum %d\n", count, n, m, q, check)
}
