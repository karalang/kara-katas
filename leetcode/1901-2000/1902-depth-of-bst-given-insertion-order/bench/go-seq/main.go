// LeetCode #1902 bench -- Go: the star arm (predecessor and
// successor depths in a treap keyed by value, Go having no
// ordered map) on 40 rounds of a shuffled permutation of 20000
// from the LCG.
package main

import "fmt"

type node struct {
	key, depth int64
	prio       uint32
	left       *node
	right      *node
}

func rotRight(t *node) *node {
	l := t.left
	t.left = l.right
	l.right = t
	return l
}

func rotLeft(t *node) *node {
	r := t.right
	t.right = r.left
	r.left = t
	return r
}

func insert(t, nd *node) *node {
	if t == nil {
		return nd
	}
	if nd.prio < t.prio {
		if nd.key < t.key {
			t.left = insert(t.left, nd)
			return rotRight(t)
		}
		t.right = insert(t.right, nd)
		return rotLeft(t)
	}
	if nd.key < t.key {
		t.left = insert(t.left, nd)
	} else {
		t.right = insert(t.right, nd)
	}
	return t
}

func bstDepth(order []int64) int64 {
	var root *node
	var best int64
	for i, v := range order {
		d := int64(1)
		var pred, succ *node
		for t := root; t != nil; {
			if v < t.key {
				succ = t
				t = t.left
			} else {
				pred = t
				t = t.right
			}
		}
		if pred != nil && pred.depth+1 > d {
			d = pred.depth + 1
		}
		if succ != nil && succ.depth+1 > d {
			d = succ.depth + 1
		}
		root = insert(root, &node{key: v, depth: d, prio: uint32(i+1) * 2654435761})
		if d > best {
			best = d
		}
	}
	return best
}

func main() {
	var seed int64 = 1902
	var check int64
	for round := 0; round < 40; round++ {
		a := make([]int64, 20000)
		for i := range a {
			a[i] = int64(i + 1)
		}
		for i := 19999; i > 0; i-- {
			seed = (seed*1103515245 + 12345) % 2147483648
			r1 := seed / 65536
			seed = (seed*1103515245 + 12345) % 2147483648
			j := (r1*32768 + seed/65536) % int64(i+1)
			a[i], a[j] = a[j], a[i]
		}
		got := bstDepth(a)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("40 rounds of 20000 shuffled: checksum %d\n", check)
}
