// LeetCode #3067 -- the bench twin of servers.kara in Go.
package main

import "fmt"

type arc struct {
	to int
	w  int64
}

type frame struct {
	v, parent int
	dist      int64
}

func countPairs(edges [][3]int64, signalSpeed int64) []int64 {
	n := len(edges) + 1
	adj := make([][]arc, n)
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]], arc{int(e[1]), e[2]})
		adj[e[1]] = append(adj[e[1]], arc{int(e[0]), e[2]})
	}
	answer := make([]int64, n)
	stack := make([]frame, 0, n)
	for c := 0; c < n; c++ {
		before := int64(0)
		for _, a := range adj[c] {
			count := int64(0)
			stack = append(stack, frame{a.to, c, a.w})
			for len(stack) > 0 {
				f := stack[len(stack)-1]
				stack = stack[:len(stack)-1]
				if f.dist%signalSpeed == 0 {
					count++
				}
				for _, b := range adj[f.v] {
					if b.to != f.parent {
						stack = append(stack, frame{b.to, f.v, f.dist + b.w})
					}
				}
			}
			answer[c] += before * count
			before += count
		}
	}
	return answer
}

var seed int64 = 3067

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size, rounds := 20, 1000, 2
	trees := make([][][3]int64, 0, count)
	for t := 0; t < count; t++ {
		edges := make([][3]int64, 0, size-1)
		for v := 1; v < size; v++ {
			u := nextRandom() % int64(v)
			w := 1 + nextRandom()%1000
			edges = append(edges, [3]int64{u, int64(v), w})
		}
		trees = append(trees, edges)
	}
	check := int64(0)
	for round := 0; round < rounds; round++ {
		for _, edges := range trees {
			for _, x := range countPairs(edges, int64(2+round)) {
				check = (check*31 + x) % 1000000007
			}
		}
	}
	fmt.Printf("%d trees of %d servers, %d rounds: checksum %d\n", count, size, rounds, check)
}
