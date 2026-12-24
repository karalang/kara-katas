// LeetCode #2603 bench -- Go: 20 random trees from the LCG, 1..32768
// vertices each (vertex i hangs off a uniform earlier
// vertex, then a coin with probability 1/8), the star
// leaf-pruning arm on each, n and the answer folded
// into the checksum.

package main

import "fmt"

func collectCoins(coins []int64, edges [][2]int64) int64 {
	n := int64(len(coins))
	if n <= 1 {
		return 0
	}
	adj := make([][]int64, n)
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]], e[1])
		adj[e[1]] = append(adj[e[1]], e[0])
	}
	degree := make([]int64, n)
	for u := range adj {
		degree[u] = int64(len(adj[u]))
	}
	removed := make([]bool, n)
	var queue []int64
	for u := int64(0); u < n; u++ {
		if degree[u] == 1 && coins[u] == 0 {
			queue = append(queue, u)
		}
	}
	for head := 0; head < len(queue); head++ {
		u := queue[head]
		if removed[u] || coins[u] == 1 || degree[u] != 1 {
			continue
		}
		removed[u] = true
		for _, v := range adj[u] {
			if !removed[v] {
				degree[v]--
				if degree[v] == 1 && coins[v] == 0 {
					queue = append(queue, v)
				}
			}
		}
	}
	for layer := 0; layer < 2; layer++ {
		var leaves []int64
		for u := int64(0); u < n; u++ {
			if !removed[u] && degree[u] == 1 {
				leaves = append(leaves, u)
			}
		}
		for _, u := range leaves {
			removed[u] = true
		}
		for _, u := range leaves {
			for _, v := range adj[u] {
				if !removed[v] {
					degree[v]--
				}
			}
		}
	}
	var kept int64
	for _, e := range edges {
		if !removed[e[0]] && !removed[e[1]] {
			kept++
		}
	}
	return 2 * kept
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func fold(check, got int64) int64 {
	return (check*131 + got) % 1000000007
}

func main() {
	var seed int64 = 2603
	var check int64
	for c := 0; c < 20; c++ {
		n := 1 + nextRandom(&seed)%32768
		var edges [][2]int64
		for i := int64(1); i < n; i++ {
			edges = append(edges,
				[2]int64{nextRandom(&seed) % i, i})
		}
		coins := make([]int64, n)
		for i := range coins {
			if nextRandom(&seed)%8 == 0 {
				coins[i] = 1
			}
		}
		check = fold(check, n)
		check = fold(check, collectCoins(coins, edges))
	}
	fmt.Printf("20 random trees: checksum %d\n", check)
}
