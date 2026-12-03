// Mirror of diameter.kara (the ★ arm) and its bench.
package main

import "fmt"

type edge struct{ a, b int64 }

func farthest(adjacent [][]int64, start int64) (int64, int64) {
	distance := make([]int64, len(adjacent))
	for i := range distance {
		distance[i] = -1
	}
	distance[start] = 0
	queue := []int64{start}
	head := 0
	bestNode, bestDist := start, int64(0)
	for head < len(queue) {
		node := queue[head]
		head++
		if distance[node] > bestDist {
			bestNode, bestDist = node, distance[node]
		}
		for _, next := range adjacent[node] {
			if distance[next] < 0 {
				distance[next] = distance[node] + 1
				queue = append(queue, next)
			}
		}
	}
	return bestNode, bestDist
}

func diameter(edges []edge) int64 {
	adjacent := make([][]int64, len(edges)+1)
	for _, e := range edges {
		adjacent[e.a] = append(adjacent[e.a], e.b)
		adjacent[e.b] = append(adjacent[e.b], e.a)
	}
	end, _ := farthest(adjacent, 0)
	_, d := farthest(adjacent, end)
	return d
}

func minimumDiameterAfterMerge(e1, e2 []edge) int64 {
	d1 := diameter(e1)
	d2 := diameter(e2)
	return max(d1, d2, (d1+1)/2+(d2+1)/2+1)
}

var seed int64 = 3203

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func draw(reach int64) []edge {
	edges := make([]edge, 0, 99999)
	for i := int64(1); i < 100000; i++ {
		edges = append(edges, edge{i - 1 - nextRandom()%min(i, reach), i})
	}
	return edges
}

func main() {
	var pairs [][2][]edge
	for _, reach := range []int64{10, 100, 1000, 100000} {
		e1 := draw(reach)
		e2 := draw(reach)
		pairs = append(pairs, [2][]edge{e1, e2})
	}
	var total, check int64
	for round := 0; round < 5; round++ {
		for _, p := range pairs {
			d := minimumDiameterAfterMerge(p[0], p[1])
			total += d
			check = (check*31 + d) % 1000000007
		}
	}
	fmt.Printf("4 pairs of trees of 100000 nodes, 5 rounds: diameter sum %d, checksum %d\n", total, check)
}
