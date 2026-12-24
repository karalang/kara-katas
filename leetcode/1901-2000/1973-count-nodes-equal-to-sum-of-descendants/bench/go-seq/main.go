// LeetCode #1973 bench -- Go: the star arm (build a Node tree
// from the level-order array, then a post-order walk returning
// (subtree sum, matching count)) on 100 rounds of 32767-slot
// complete trees, values in 0..5 from the LCG.
package main

import "fmt"

type Node struct {
	val   int64
	left  *Node
	right *Node
}

func build(level []int64, i int64) *Node {
	if i >= int64(len(level)) || level[i] == -1 {
		return nil
	}
	return &Node{val: level[i], left: build(level, 2*i+1), right: build(level, 2*i+2)}
}

func post(node *Node) (int64, int64) {
	if node == nil {
		return 0, 0
	}
	ls, lc := post(node.left)
	rs, rc := post(node.right)
	var hit int64
	if node.val == ls+rs {
		hit = 1
	}
	return node.val + ls + rs, lc + rc + hit
}

func countNodesDescendantSum(level []int64) int64 {
	_, count := post(build(level, 0))
	return count
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func benchCase(seed *int64, n int64) []int64 {
	a := make([]int64, n)
	for i := range a {
		a[i] = nextRandom(seed) % 6
	}
	return a
}

func main() {
	var seed int64 = 1973
	var check int64
	for round := 0; round < 100; round++ {
		got := countNodesDescendantSum(benchCase(&seed, 32767))
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("100 rounds of 32767 complete-tree: checksum %d\n", check)
}
