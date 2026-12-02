// LeetCode #2685: Count the Number of Complete Components -- benchmark.
// The ★ arm's union-find: each root counts its component's vertices and
// edges. The same workload as components.kara, components.rs,
// components.c and components.py.
package main

import "fmt"

func find(parent []int64, v int64) int64 {
	for parent[v] != v {
		parent[v] = parent[parent[v]]
		v = parent[v]
	}
	return v
}

func countCompleteComponents(n int64, edges [][]int64) int64 {
	parent := make([]int64, n)
	for v := range parent {
		parent[v] = int64(v)
	}
	for _, e := range edges {
		a := find(parent, e[0])
		b := find(parent, e[1])
		if a != b {
			parent[a] = b
		}
	}
	vertices := make([]int64, n)
	links := make([]int64, n)
	for v := int64(0); v < n; v++ {
		vertices[find(parent, v)]++
	}
	for _, e := range edges {
		links[find(parent, e[0])]++
	}
	var complete int64
	for v := int64(0); v < n; v++ {
		if vertices[v] > 0 && links[v] == vertices[v]*(vertices[v]-1)/2 {
			complete++
		}
	}
	return complete
}

var seed int64 = 2685

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	var n int64 = 100000
	var pairs [][2]int64
	var start int64
	for start < n {
		size := nextRandom()%5 + 1
		if size > n-start {
			size = n - start
		}
		for a := start; a < start+size; a++ {
			for b := a + 1; b < start+size; b++ {
				pairs = append(pairs, [2]int64{a, b})
			}
		}
		start += size
	}
	present := make([]bool, len(pairs))
	for k := range present {
		present[k] = nextRandom()%10 < 9
	}
	var check int64
	for pass := int64(0); pass < 60; pass++ {
		for i := 0; i < 2000; i++ {
			k := nextRandom() % int64(len(pairs))
			present[k] = !present[k]
		}
		var edges [][]int64
		for k := range pairs {
			if present[k] {
				edges = append(edges, []int64{pairs[k][0], pairs[k][1]})
			}
		}
		check = (check*1009 + countCompleteComponents(n, edges) + pass) % 1000000007
	}
	fmt.Printf("60 passes over %d vertices in %d possible edges: checksum %d\n", n, len(pairs), check)
}
