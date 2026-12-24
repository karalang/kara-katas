// LeetCode #3515 bench -- Go: the star arm
// (Euler tour plus a Fenwick tree: subtree
// range-add of each update's delta, point
// query at tin[x] added to the initial root
// distance) on 30 random cases of
// n = 10000, q = 10000 from the LCG (seed
// 3515): a random recursive tree with
// weights in 1..=10000, then queries drawn
// half updates of a uniform edge, half
// distance queries. Generation is inside
// the timed region. The checksum folds in
// every answer.
package main

import "fmt"

func fenwickAdd(bit []int64, n, idx, delta int64) {
	for idx <= n+1 {
		bit[idx] += delta
		idx += idx & -idx
	}
}

func fenwickSum(bit []int64, idx int64) int64 {
	var total int64
	for idx > 0 {
		total += bit[idx]
		idx -= idx & -idx
	}
	return total
}

func treeQueries(n int64, edges, queries [][]int64) []int64 {
	if n == 0 {
		return nil
	}
	adj := make([][][2]int64, n+1)
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]], [2]int64{e[1], e[2]})
		adj[e[1]] = append(adj[e[1]], [2]int64{e[0], e[2]})
	}
	parent := make([]int64, n+1)
	edgeW := make([]int64, n+1)
	dist := make([]int64, n+1)
	tin := make([]int64, n+1)
	tout := make([]int64, n+1)
	var timer int64 = 1
	// (node, parent, root distance, is-exit)
	type frame struct {
		u, p, d int64
		exit    bool
	}
	stack := []frame{{1, 0, 0, false}}
	for len(stack) > 0 {
		top := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		if top.exit {
			tout[top.u] = timer - 1
		} else {
			tin[top.u] = timer
			timer++
			dist[top.u] = top.d
			stack = append(stack, frame{top.u, top.p, top.d, true})
			for _, e := range adj[top.u] {
				if e[0] != top.p {
					parent[e[0]] = top.u
					edgeW[e[0]] = e[1]
					stack = append(stack,
						frame{e[0], top.u, top.d + e[1], false})
				}
			}
		}
	}
	bit := make([]int64, n+3)
	var ans []int64
	for _, q := range queries {
		if q[0] == 1 {
			child := q[2]
			if parent[q[1]] == q[2] {
				child = q[1]
			}
			delta := q[3] - edgeW[child]
			edgeW[child] = q[3]
			fenwickAdd(bit, n, tin[child], delta)
			fenwickAdd(bit, n, tout[child]+1, -delta)
		} else {
			ans = append(ans, dist[q[1]]+fenwickSum(bit, tin[q[1]]))
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func randomCase(seed *int64, n, q, wmax int64) ([][]int64, [][]int64) {
	var edges [][]int64
	for node := int64(2); node <= n; node++ {
		parent := 1 + nextRandom(seed)%(node-1)
		w := 1 + nextRandom(seed)%wmax
		edges = append(edges, []int64{parent, node, w})
	}
	var queries [][]int64
	for i := int64(0); i < q; i++ {
		t := nextRandom(seed) % 2
		if t == 0 && n > 1 {
			e := edges[nextRandom(seed)%(n-1)]
			flip := nextRandom(seed) % 2
			w := 1 + nextRandom(seed)%wmax
			if flip == 0 {
				queries = append(queries, []int64{1, e[0], e[1], w})
			} else {
				queries = append(queries, []int64{1, e[1], e[0], w})
			}
		} else {
			queries = append(queries,
				[]int64{2, 1 + nextRandom(seed) % n})
		}
	}
	return edges, queries
}

func main() {
	var seed int64 = 3515
	var check int64
	for c := 0; c < 30; c++ {
		edges, queries := randomCase(&seed, 10000, 10000, 10000)
		for _, x := range treeQueries(10000, edges, queries) {
			check = (check*131 + x%1000000007) % 1000000007
		}
	}
	fmt.Printf("30 random cases: checksum %d\n", check)
}
