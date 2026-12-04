// LeetCode #3331 -- the bench in Go, the ★ arm: one walk keeps, for each
// letter, the stack of ancestors that carry it, and a node's new parent
// is the top of its letter's stack, or its old parent; a second walk over
// the new tree adds up the sizes. 22 trees of 100000 nodes.
package main

import (
	"fmt"
	"strings"
)

type change struct {
	stacks    [26][]int64
	newParent []int64
}

func reparent(x int64, children [][]int64, letters string, parent []int64, c *change) {
	letter := letters[x] - 'a'
	if x > 0 {
		stack := c.stacks[letter]
		if len(stack) == 0 {
			c.newParent[x] = parent[x]
		} else {
			c.newParent[x] = stack[len(stack)-1]
		}
	}
	c.stacks[letter] = append(c.stacks[letter], x)
	for _, y := range children[x] {
		reparent(y, children, letters, parent, c)
	}
	c.stacks[letter] = c.stacks[letter][:len(c.stacks[letter])-1]
}

func sizeOf(x int64, children [][]int64, sizes []int64) int64 {
	var total int64 = 1
	for _, y := range children[x] {
		total += sizeOf(y, children, sizes)
	}
	sizes[x] = total
	return total
}

func findSubtreeSizes(parent []int64, s string) []int64 {
	n := int64(len(parent))
	children := make([][]int64, n)
	for i := int64(1); i < n; i++ {
		children[parent[i]] = append(children[parent[i]], i)
	}
	c := &change{newParent: make([]int64, n)}
	c.newParent[0] = -1
	reparent(0, children, s, parent, c)
	changed := make([][]int64, n)
	for i := int64(1); i < n; i++ {
		changed[c.newParent[i]] = append(changed[c.newParent[i]], i)
	}
	sizes := make([]int64, n)
	sizeOf(0, changed, sizes)
	return sizes
}

var seed int64 = 3331

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func randomLetters(n, top int64) string {
	letters := "abcdefghijklmnopqrstuvwxyz"
	var b strings.Builder
	for i := int64(0); i < n; i++ {
		at := nextRandom() % top
		b.WriteString(letters[at : at+1])
	}
	return b.String()
}

func main() {
	// 22 trees of 100000 nodes, the constraints' most, all drawn before
	// any is answered: by turns each node's parent drawn from all the
	// nodes before it, or from the three just before it, so the tree is
	// deep; letters from the first 1 to 26
	const n = 100000
	type tcase struct {
		parent []int64
		s      string
	}
	var cases []tcase
	for t := 0; t < 22; t++ {
		parent := make([]int64, n)
		for i := int64(0); i < n; i++ {
			if i == 0 {
				parent[i] = -1
			} else if t%2 == 0 {
				parent[i] = nextRandom() % i
			} else {
				parent[i] = max(0, i-1-nextRandom()%3)
			}
		}
		top := 1 + nextRandom()%26
		cases = append(cases, tcase{parent, randomLetters(n, top)})
	}
	var total, check int64
	for _, c := range cases {
		for _, z := range findSubtreeSizes(c.parent, c.s) {
			total += z
			check = (check*31 + z) % 1000000007
		}
	}
	fmt.Printf("%d trees of 100000 nodes: sum %d, checksum %d\n", len(cases), total, check)
}
