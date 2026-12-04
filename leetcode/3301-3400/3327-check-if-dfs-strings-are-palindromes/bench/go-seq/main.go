// LeetCode #3327 -- the bench in Go, the ★ arm: one walk from the root
// writes the post-order string, each node's string the stretch its
// subtree wrote; Manacher's algorithm over the string with `#` between
// letters says whether each stretch is a palindrome. 18 trees of 100000
// nodes.
package main

import (
	"fmt"
	"strings"
)

type walker struct {
	order         []byte
	start, finish []int64
}

func (w *walker) walk(x int64, children [][]int64, s string) {
	w.start[x] = int64(len(w.order))
	for _, y := range children[x] {
		w.walk(y, children, s)
	}
	w.order = append(w.order, s[x])
	w.finish[x] = int64(len(w.order)) - 1
}

func findAnswer(parent []int64, s string) []bool {
	n := int64(len(parent))
	children := make([][]int64, n)
	for i := int64(1); i < n; i++ {
		children[parent[i]] = append(children[parent[i]], i)
	}
	w := &walker{start: make([]int64, n), finish: make([]int64, n)}
	w.walk(0, children, s)
	t := []byte{'#'}
	for _, c := range w.order {
		t = append(t, c, '#')
	}
	m := int64(len(t))
	radius := make([]int64, m)
	var centre, right int64
	for i := int64(0); i < m; i++ {
		var r int64
		if i < right {
			r = min(radius[2*centre-i], right-i)
		}
		for i-r-1 >= 0 && i+r+1 < m && t[i-r-1] == t[i+r+1] {
			r++
		}
		radius[i] = r
		if i+r > right {
			centre, right = i, i+r
		}
	}
	answer := make([]bool, n)
	for x := int64(0); x < n; x++ {
		answer[x] = radius[w.start[x]+w.finish[x]+1] >= w.finish[x]-w.start[x]+1
	}
	return answer
}

var seed int64 = 3327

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
	// 18 trees of 100000 nodes, the constraints' most, all drawn before
	// any is answered: by turns each node's parent drawn from all the
	// nodes before it, or from the three just before it, so the tree is
	// deep; letters from the first 1 to 3
	const n = 100000
	type tcase struct {
		parent []int64
		s      string
	}
	var cases []tcase
	for t := 0; t < 18; t++ {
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
		top := 1 + nextRandom()%3
		cases = append(cases, tcase{parent, randomLetters(n, top)})
	}
	var yes, check int64
	for _, c := range cases {
		for _, a := range findAnswer(c.parent, c.s) {
			var bit int64
			if a {
				bit = 1
			}
			yes += bit
			check = (check*3 + bit + 1) % 1000000007
		}
	}
	fmt.Printf("%d trees of 100000 nodes: %d palindromes, checksum %d\n", len(cases), yes, check)
}
