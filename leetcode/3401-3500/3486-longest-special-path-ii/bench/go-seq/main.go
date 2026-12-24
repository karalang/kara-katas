// LeetCode #3486 bench -- Go: the star arm (DFS
// keeping the two largest previous-occurrence depths
// on the root path; window top is the second-largest
// prev plus one) on 50 trees of 20000 nodes from the
// LCG (seed 3486), each node i > 0 attached to a
// uniform earlier parent with length 1..10, values
// in 0..63. Generation is inside the timed region.
// The checksum folds in both answer components.
package main

import "fmt"

type adjEdge struct {
	to int64
	w  int64
}

type frame struct {
	node, parent, depth, dist, stage int64
	prevLast, oldTop1, oldTop2       int64
}

func longestSpecialPathII(edges [][3]int64, nums []int64) [2]int64 {
	n := len(nums)
	if n == 0 {
		return [2]int64{0, 0}
	}
	adj := make([][]adjEdge, n)
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]], adjEdge{e[1], e[2]})
		adj[e[1]] = append(adj[e[1]], adjEdge{e[0], e[2]})
	}
	last := make(map[int64]int64)
	var prefix []int64
	var top1, top2 int64 = -1, -1
	var bestLen int64
	var bestNodes int64 = 1
	stack := []frame{{node: 0, parent: -1, prevLast: -1, oldTop1: -1, oldTop2: -1}}
	for len(stack) > 0 {
		fr := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		if fr.stage == 1 {
			if fr.prevLast < 0 {
				delete(last, nums[fr.node])
			} else {
				last[nums[fr.node]] = fr.prevLast
			}
			top1, top2 = fr.oldTop1, fr.oldTop2
			continue
		}
		v := nums[fr.node]
		prev, ok := last[v]
		if !ok {
			prev = -1
		}
		oldTop1, oldTop2 := top1, top2
		if prev > top1 {
			top2, top1 = top1, prev
		} else if prev > top2 {
			top2 = prev
		}
		last[v] = fr.depth
		if int64(len(prefix)) == fr.depth {
			prefix = append(prefix, fr.dist)
		} else {
			prefix[fr.depth] = fr.dist
		}
		left := top2 + 1
		cand := fr.dist - prefix[left]
		nodes := fr.depth - left + 1
		if cand > bestLen || (cand == bestLen && nodes < bestNodes) {
			bestLen, bestNodes = cand, nodes
		}
		stack = append(stack, frame{
			node: fr.node, parent: fr.parent, depth: fr.depth,
			dist: fr.dist, stage: 1, prevLast: prev,
			oldTop1: oldTop1, oldTop2: oldTop2,
		})
		neighbours := adj[fr.node]
		for i := 0; i < len(neighbours); i++ {
			e := neighbours[len(neighbours)-1-i]
			if e.to != fr.parent {
				stack = append(stack, frame{
					node: e.to, parent: fr.node, depth: fr.depth + 1,
					dist: fr.dist + e.w, prevLast: -1,
					oldTop1: -1, oldTop2: -1,
				})
			}
		}
	}
	return [2]int64{bestLen, bestNodes}
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3486
	var check int64
	for c := 0; c < 50; c++ {
		edges := make([][3]int64, 0, 19999)
		for i := int64(1); i < 20000; i++ {
			p := nextRandom(&seed) % i
			edges = append(edges, [3]int64{p, i, 1 + nextRandom(&seed)%10})
		}
		nums := make([]int64, 0, 20000)
		for i := 0; i < 20000; i++ {
			nums = append(nums, nextRandom(&seed)%64)
		}
		got := longestSpecialPathII(edges, nums)
		check = (check*131 + got[0]) % 1000000007
		check = (check*131 + got[1]) % 1000000007
	}
	fmt.Printf("50 random cases: checksum %d\n", check)
}
