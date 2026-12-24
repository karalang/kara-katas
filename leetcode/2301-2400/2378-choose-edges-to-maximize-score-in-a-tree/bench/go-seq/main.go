// LeetCode #2378 bench -- Go: the star arm (recursive
// blocked/free tree DP, best positive child-edge gain) on 2000
// random cases from the LCG: 1..100 nodes, each node hanging off
// an earlier one, weights -10..10.
package main

import "fmt"

func maxScore(edges [][]int64) int64 {
	n := len(edges)
	if n == 0 {
		return 0
	}
	children := make([][][2]int64, n)
	for i := 1; i < n; i++ {
		p := edges[i][0]
		children[p] = append(children[p], [2]int64{int64(i), edges[i][1]})
	}
	var dfs func(node int64) (int64, int64)
	dfs = func(node int64) (int64, int64) {
		var blocked int64
		var gain int64
		for _, cw := range children[node] {
			childBlocked, childFree := dfs(cw[0])
			blocked += childFree
			if cand := cw[1] + childBlocked - childFree; cand > gain {
				gain = cand
			}
		}
		return blocked, blocked + gain
	}
	_, free := dfs(0)
	return free
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2378
	var check int64
	for c := 0; c < 2000; c++ {
		n := 1 + nextRandom(&seed)%100
		edges := [][]int64{{-1, -1}}
		for i := int64(1); i < n; i++ {
			parent := nextRandom(&seed) % i
			weight := nextRandom(&seed)%21 - 10
			edges = append(edges, []int64{parent, weight})
		}
		got := maxScore(edges)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("2000 random cases: checksum %d\n", check)
}
