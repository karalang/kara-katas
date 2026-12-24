// LeetCode #2479 bench -- Go: the star arm (subtree sums
// plus a binary trie of finished, disjoint subtrees,
// queried before descending and inserted after) on 24
// random cases from the LCG: 500..1999 nodes each, node
// i > 0 hung on a uniform earlier parent, values
// 1 + (hi % 30000) * 32768 + lo from two LCG draws, so
// up to about 10^9 as in the constraints.
package main

import "fmt"

func trieInsert(next0, next1 *[]int64, x int64) {
	var node int64
	for bit := int64(47); bit >= 0; bit-- {
		if (x>>bit)&1 == 0 {
			if (*next0)[node] < 0 {
				(*next0)[node] = int64(len(*next0))
				*next0 = append(*next0, -1)
				*next1 = append(*next1, -1)
			}
			node = (*next0)[node]
		} else {
			if (*next1)[node] < 0 {
				(*next1)[node] = int64(len(*next1))
				*next0 = append(*next0, -1)
				*next1 = append(*next1, -1)
			}
			node = (*next1)[node]
		}
	}
}

func trieQuery(next0, next1 []int64, x int64) int64 {
	var node, best int64
	for bit := int64(47); bit >= 0; bit-- {
		if (x>>bit)&1 == 0 {
			if next1[node] >= 0 {
				best |= 1 << bit
				node = next1[node]
			} else {
				node = next0[node]
			}
		} else {
			if next0[node] >= 0 {
				best |= 1 << bit
				node = next0[node]
			} else {
				node = next1[node]
			}
		}
	}
	return best
}

func maxXor(n int64, edges [][2]int64, values []int64) int64 {
	if n < 2 {
		return 0
	}
	adjacent := make([][]int64, n)
	for _, e := range edges {
		adjacent[e[0]] = append(adjacent[e[0]], e[1])
		adjacent[e[1]] = append(adjacent[e[1]], e[0])
	}
	parent := make([]int64, n)
	for i := range parent {
		parent[i] = -1
	}
	var order []int64
	stack := []int64{0}
	parent[0] = 0
	for len(stack) > 0 {
		node := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		order = append(order, node)
		for _, child := range adjacent[node] {
			if parent[child] < 0 {
				parent[child] = node
				stack = append(stack, child)
			}
		}
	}
	sums := make([]int64, n)
	copy(sums, values)
	for i := len(order) - 1; i >= 0; i-- {
		node := order[i]
		if node != 0 {
			sums[parent[node]] += sums[node]
		}
	}
	next0 := []int64{-1}
	next1 := []int64{-1}
	var inserted, best int64
	nodes := []int64{0}
	parents := []int64{-1}
	states := []int64{0}
	for len(nodes) > 0 {
		node := nodes[len(nodes)-1]
		nodes = nodes[:len(nodes)-1]
		par := parents[len(parents)-1]
		parents = parents[:len(parents)-1]
		state := states[len(states)-1]
		states = states[:len(states)-1]
		if state == 1 {
			trieInsert(&next0, &next1, sums[node])
			inserted++
		} else {
			if inserted > 0 {
				if got := trieQuery(next0, next1, sums[node]); got > best {
					best = got
				}
			}
			nodes = append(nodes, node)
			parents = append(parents, par)
			states = append(states, 1)
			for _, child := range adjacent[node] {
				if child != par {
					nodes = append(nodes, child)
					parents = append(parents, node)
					states = append(states, 0)
				}
			}
		}
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2479
	var check int64
	for c := 0; c < 24; c++ {
		n := 500 + nextRandom(&seed)%1500
		var edges [][2]int64
		for i := int64(1); i < n; i++ {
			edges = append(edges, [2]int64{nextRandom(&seed) % i, i})
		}
		var values []int64
		for i := int64(0); i < n; i++ {
			hi := nextRandom(&seed)
			lo := nextRandom(&seed)
			values = append(values, 1+(hi%30000)*32768+lo)
		}
		got := maxXor(n, edges, values)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("24 random cases: checksum %d\n", check)
}
