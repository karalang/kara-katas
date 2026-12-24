// LeetCode #3425 bench -- Go: the star arm
// (sliding-window DFS with a last-occurrence map and
// root-distance prefixes) on 50 trees from the LCG,
// each 20000 nodes: nums[i] in 0..63, and node i > 0
// attached to a uniform earlier parent with length
// 1..10. Both answer components fold into the
// checksum. Generation is inside the timed region.
package main

import "fmt"

type frame struct {
	node, parent, depth, dist, stage, prevLast, oldLeft int64
}

func longestSpecialPath(edges [][3]int64, nums []int64) [2]int64 {
	n := len(nums)
	if n == 0 {
		return [2]int64{0, 0}
	}
	adj := make([][][2]int64, n)
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]], [2]int64{e[1], e[2]})
		adj[e[1]] = append(adj[e[1]], [2]int64{e[0], e[2]})
	}
	last := make(map[int64]int64)
	var prefix []int64
	var left int64
	var bestLen int64
	bestNodes := int64(1)
	stack := []frame{{node: 0, parent: -1, prevLast: -1}}
	for len(stack) > 0 {
		fr := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		if fr.stage == 1 {
			if fr.prevLast < 0 {
				delete(last, nums[fr.node])
			} else {
				last[nums[fr.node]] = fr.prevLast
			}
			left = fr.oldLeft
			continue
		}
		v := nums[fr.node]
		prev, ok := last[v]
		if !ok {
			prev = -1
		}
		oldLeft := left
		if prev+1 > left {
			left = prev + 1
		}
		last[v] = fr.depth
		if int64(len(prefix)) == fr.depth {
			prefix = append(prefix, fr.dist)
		} else {
			prefix[fr.depth] = fr.dist
		}
		cand := fr.dist - prefix[left]
		nodes := fr.depth - left + 1
		if cand > bestLen || (cand == bestLen && nodes < bestNodes) {
			bestLen = cand
			bestNodes = nodes
		}
		stack = append(stack, frame{node: fr.node, parent: fr.parent,
			depth: fr.depth, dist: fr.dist, stage: 1,
			prevLast: prev, oldLeft: oldLeft})
		nbrs := adj[fr.node]
		for i := 0; i < len(nbrs); i++ {
			to := nbrs[len(nbrs)-1-i][0]
			w := nbrs[len(nbrs)-1-i][1]
			if to != fr.parent {
				stack = append(stack, frame{node: to, parent: fr.node,
					depth: fr.depth + 1, dist: fr.dist + w, prevLast: -1})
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
	var seed int64 = 3425
	var check int64
	for q := 0; q < 50; q++ {
		var edges [][3]int64
		var nums []int64
		for i := int64(0); i < 20000; i++ {
			nums = append(nums, nextRandom(&seed)%64)
			if i > 0 {
				p := nextRandom(&seed) % i
				edges = append(edges, [3]int64{p, i, 1 + nextRandom(&seed)%10})
			}
		}
		got := longestSpecialPath(edges, nums)
		check = (check*131 + got[0]) % 1000000007
		check = (check*131 + got[1]) % 1000000007
	}
	fmt.Printf("50 queries: checksum %d\n", check)
}
