// LeetCode #3241 -- a node is marked 1 after an odd neighbour reaches
// it, 2 after an even one, so the time to mark everything from a start
// is its longest path out, each node on it weighing 1 if odd and 2 if
// even, the start itself free. Rerooting: a sweep up the tree keeps
// each node's two best paths down through different children, and a
// sweep down hands every child the best path that leaves through its
// parent. O(n)
package main

import "fmt"

func weight(v int) int64 {
	if v%2 == 1 {
		return 1
	}
	return 2
}

func timeTaken(edges [][2]int) []int64 {
	n := len(edges) + 1
	nextTo := make([][]int, n)
	for _, e := range edges {
		nextTo[e[0]] = append(nextTo[e[0]], e[1])
		nextTo[e[1]] = append(nextTo[e[1]], e[0])
	}
	// a breadth-first order from node 0, parents before children
	parent := make([]int, n)
	for v := range parent {
		parent[v] = -1
	}
	order := []int{0}
	for head := 0; head < len(order); head++ {
		u := order[head]
		for _, v := range nextTo[u] {
			if v != parent[u] {
				parent[v] = u
				order = append(order, v)
			}
		}
	}
	// the best and second best paths down, and the child the best runs
	// through
	best := make([]int64, n)
	second := make([]int64, n)
	through := make([]int, n)
	for v := range through {
		through[v] = -1
	}
	for k := n - 1; k >= 1; k-- {
		v := order[k]
		p := parent[v]
		path := weight(v) + best[v]
		if path > best[p] {
			second[p] = best[p]
			best[p] = path
			through[p] = v
		} else if path > second[p] {
			second[p] = path
		}
	}
	// the best path leaving each node through its parent
	up := make([]int64, n)
	for k := 1; k < n; k++ {
		v := order[k]
		p := parent[v]
		sideways := best[p]
		if through[p] == v {
			sideways = second[p]
		}
		up[v] = weight(p) + max(up[p], sideways)
	}
	times := make([]int64, n)
	for v := range times {
		times[v] = max(best[v], up[v])
	}
	return times
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func randomTree(n, reach int64, seed *int64) [][2]int {
	// node v joined to one of the reach nodes before it, or any before
	// it when it has fewer
	edges := make([][2]int, 0, n-1)
	for v := int64(1); v < n; v++ {
		edges = append(edges, [2]int{int(v), int(v - 1 - nextRandom(seed)%min(v, reach))})
	}
	return edges
}

func main() {
	// 16 random trees of 100000 nodes, the constraints' most, each node
	// joined to one of the 1 to 1000 nodes before it; all drawn before
	// any is answered
	seed := int64(3241)
	trees := [][][2]int{}
	for t := 0; t < 16; t++ {
		reach := 1 + nextRandom(&seed)%1000
		trees = append(trees, randomTree(100000, reach, &seed))
	}
	total, check := int64(0), int64(0)
	for _, edges := range trees {
		times := timeTaken(edges)
		largest, folded := int64(0), int64(0)
		for _, t := range times {
			largest = max(largest, t)
			folded = (folded*31 + t) % 1000000007
		}
		total += largest
		check = (check*31 + folded) % 1000000007
	}
	fmt.Printf("16 trees of 100000 nodes: largest-time sum %d, checksum %d\n", total, check)
}
