// LeetCode #1483 bench -- Go: the star arm, binary lifting. up[j][i] is
// the 2^j-th ancestor of i (or -1), built level by level; a query walks
// the bits of k.
package main

import "fmt"

type TreeAncestor struct {
	up  [][]int32
	log int
}

func NewTreeAncestor(n int32, parent []int32) *TreeAncestor {
	log := 1
	for (1 << log) <= int(n) {
		log++
	}
	up := [][]int32{parent}
	for j := 1; j < log; j++ {
		prev := up[j-1]
		level := make([]int32, n)
		for i := int32(0); i < n; i++ {
			mid := prev[i]
			if mid == -1 {
				level[i] = -1
			} else {
				level[i] = prev[mid]
			}
		}
		up = append(up, level)
	}
	return &TreeAncestor{up: up, log: log}
}

func (t *TreeAncestor) GetKthAncestor(node, k int32) int32 {
	cur := node
	bit := 0
	for k > 0 && cur != -1 {
		if k%2 == 1 {
			if bit < t.log {
				cur = t.up[bit][cur]
			} else {
				cur = -1
			}
		}
		k /= 2
		bit++
	}
	return cur
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(1483)
	parent := make([]int32, 0, 200000)
	parent = append(parent, -1)
	for i := int64(1); i < 200000; i++ {
		p := i - 1 - nextRandom(&seed)%3
		if p < 0 {
			p = 0
		}
		parent = append(parent, int32(p))
	}
	anc := NewTreeAncestor(200000, parent)
	check := int64(0)
	for q := 0; q < 1000000; q++ {
		node := int32(nextRandom(&seed) % 200000)
		k := int32(nextRandom(&seed) % 200000)
		check = (check*131 + int64(anc.GetKthAncestor(node, k)) + 1) % 1000000007
	}
	fmt.Printf("200000 nodes, 1000000 queries: checksum %d\n", check)
}
