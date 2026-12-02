// LeetCode #2581: Count Number of Possible Root Nodes -- the ★ arm in
// Go, benched: the same rerooting and the same workload as roots.kara.
package main

import "fmt"

type pair struct{ a, b int64 }

func rootCount(edges []pair, guesses []pair, k int64) int64 {
	n := len(edges) + 1
	adj := make([][]int64, n)
	for _, e := range edges {
		adj[e.a] = append(adj[e.a], e.b)
		adj[e.b] = append(adj[e.b], e.a)
	}
	guessed := make(map[pair]struct{}, len(guesses))
	for _, g := range guesses {
		guessed[g] = struct{}{}
	}
	parent := make([]int64, n)
	for i := range parent {
		parent[i] = -1
	}
	order := []int64{0}
	for i := 0; i < len(order); i++ {
		u := order[i]
		for _, v := range adj[u] {
			if v != parent[u] {
				parent[v] = u
				order = append(order, v)
			}
		}
	}
	right := make([]int64, n)
	for _, v := range order[1:] {
		if _, ok := guessed[pair{parent[v], v}]; ok {
			right[0]++
		}
	}
	var roots int64
	for _, u := range order {
		if u != 0 {
			p := parent[u]
			right[u] = right[p]
			if _, ok := guessed[pair{p, u}]; ok {
				right[u]--
			}
			if _, ok := guessed[pair{u, p}]; ok {
				right[u]++
			}
		}
		if right[u] >= k {
			roots++
		}
	}
	return roots
}

var seed int64 = 2581

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wide() int64 {
	hi := nextRandom()
	return hi*32768 + nextRandom()
}

func main() {
	trees := make([][]pair, 4)
	picks := make([][]int64, 4)
	for t := range trees {
		for v := int64(1); v < 50000; v++ {
			trees[t] = append(trees[t], pair{wide() % v, v})
			picks[t] = append(picks[t], nextRandom()%4)
		}
	}
	count := int64(len(trees))
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		for t := range trees {
			at := wide() % 49999
			picks[t][at] = nextRandom() % 4
		}
		start := check % count
		for i := int64(0); i < count; i++ {
			t := (start + i) % count
			var guesses []pair
			var down int64
			for e, edge := range trees[t] {
				p := picks[t][e]
				if p == 1 || p == 3 {
					guesses = append(guesses, edge)
					down++
				}
				if p == 2 || p == 3 {
					guesses = append(guesses, pair{edge.b, edge.a})
				}
			}
			k := down + nextRandom()%21 - 10
			check = (check*31 + rootCount(trees[t], guesses, k) + pass) % 1000000007
		}
	}
	fmt.Printf("10 passes over 4 trees of 50000 nodes: checksum %d\n", check)
}
