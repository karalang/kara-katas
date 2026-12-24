// LeetCode #2313 bench -- Go: the star arm (build a Node tree
// from the level-order array, post-order (cost0, cost1) DP) on
// 100000 random cases from the LCG: depth 2..6, leaf budget
// 2..12, target drawn last.
package main

import "fmt"

type Node struct {
	val   int64
	left  *Node
	right *Node
}

func build(level []int64, i int) *Node {
	if i >= len(level) || level[i] == -1 {
		return nil
	}
	return &Node{
		val:   level[i],
		left:  build(level, 2*i+1),
		right: build(level, 2*i+2),
	}
}

func min2(a, b int64) int64 {
	if a < b {
		return a
	}
	return b
}

func post(node *Node) (int64, int64) {
	if node == nil {
		// an absent child of a NOT node: unreachable in a
		// valid tree, priced out of every minimum below
		return 1000000, 1000000
	}
	switch node.val {
	case 0:
		return 0, 1
	case 1:
		return 1, 0
	case 5:
		child := node.left
		if child == nil {
			child = node.right
		}
		c0, c1 := post(child)
		return c1, c0
	default:
		l0, l1 := post(node.left)
		r0, r1 := post(node.right)
		switch node.val {
		case 2:
			return l0 + r0, min2(min2(l1+r0, l0+r1), l1+r1)
		case 3:
			return min2(min2(l0+r0, l0+r1), l1+r0), l1 + r1
		default:
			return min2(l0+r0, l1+r1), min2(l0+r1, l1+r0)
		}
	}
}

func minimumFlips(level []int64, result bool) int64 {
	cost0, cost1 := post(build(level, 0))
	if result {
		return cost1
	}
	return cost0
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func fill(seed *int64, a []int64, i int, depth, budget int64) {
	if depth == 0 || budget == 1 {
		a[i] = nextRandom(seed) % 2
		return
	}
	k := nextRandom(seed) % 8
	if k == 0 {
		a[i] = nextRandom(seed) % 2
	} else if k == 1 {
		a[i] = 5
		side := int(nextRandom(seed) % 2)
		fill(seed, a, 2*i+1+side, depth-1, budget)
	} else {
		a[i] = 2 + (k-2)%3
		leftBudget := 1 + nextRandom(seed)%(budget-1)
		fill(seed, a, 2*i+1, depth-1, leftBudget)
		fill(seed, a, 2*i+2, depth-1, budget-leftBudget)
	}
}

func randomCase(seed *int64) ([]int64, bool) {
	depth := 2 + nextRandom(seed)%5
	budget := 2 + nextRandom(seed)%11
	var slots int64 = 1
	for d := int64(0); d < depth+1; d++ {
		slots *= 2
	}
	a := make([]int64, slots-1)
	for i := range a {
		a[i] = -1
	}
	fill(seed, a, 0, depth, budget)
	result := nextRandom(seed)%2 == 1
	return a, result
}

func main() {
	var seed int64 = 2313
	var check int64
	for c := 0; c < 100000; c++ {
		level, result := randomCase(&seed)
		got := minimumFlips(level, result)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("100000 random cases: checksum %d\n", check)
}
