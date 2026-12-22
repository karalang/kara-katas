// LeetCode #1490 bench -- Go: the star arm (recursive struct Node,
// recursive deep clone, level-order serialize) on 20 rounds of a
// 100000-node arity-3 heap-shaped tree, values from the LCG.
package main

import "fmt"

type Node struct {
	val      int64
	children []*Node
}

func buildNode(i int, val []int64) *Node {
	node := &Node{val: val[i]}
	for k := 1; k < 4; k++ {
		if 3*i+k < len(val) {
			node.children = append(node.children, buildNode(3*i+k, val))
		}
	}
	return node
}

func cloneNode(node *Node) *Node {
	clone := &Node{val: node.val}
	for _, c := range node.children {
		clone.children = append(clone.children, cloneNode(c))
	}
	return clone
}

func serializeNode(root *Node) []int64 {
	out := []int64{root.val, -1}
	level := []*Node{root}
	for len(level) > 0 {
		var next []*Node
		for _, node := range level {
			for _, c := range node.children {
				out = append(out, c.val)
				next = append(next, c)
			}
			out = append(out, -1)
		}
		level = next
	}
	for len(out) > 0 && out[len(out)-1] == -1 {
		out = out[:len(out)-1]
	}
	return out
}

func main() {
	var seed int64 = 1490
	var check int64
	for round := 0; round < 20; round++ {
		val := make([]int64, 100000)
		for i := range val {
			seed = (seed*1103515245 + 12345) % 2147483648
			val[i] = (seed / 65536) % 1000
		}
		tokens := serializeNode(cloneNode(buildNode(0, val)))
		check = (check*131 + int64(len(tokens)) + 2) % 1000000007
		for _, x := range tokens {
			check = (check*131 + x + 2) % 1000000007
		}
	}
	fmt.Printf("20 rounds of 100000 nodes: checksum %d\n", check)
}
