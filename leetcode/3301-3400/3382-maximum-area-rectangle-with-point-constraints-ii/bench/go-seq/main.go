// LeetCode #3382 bench -- mirrors rect.kara: the points swept column by
// column, a Fenwick tree over the y ranks counting the points passed, and
// a map keeping each pair of points next to each other in a column, with
// the count between them when last seen.
package main

import (
	"fmt"
	"sort"
)

func add(tree []int64, rank int) {
	for i := rank + 1; i < len(tree); i += i & -i {
		tree[i]++
	}
}

func below(tree []int64, rank int) int64 {
	var sum int64
	for i := rank; i > 0; i -= i & -i {
		sum += tree[i]
	}
	return sum
}

func maxRectangleArea(xCoord, yCoord []int64) int64 {
	n := len(xCoord)
	ys := append([]int64(nil), yCoord...)
	sort.Slice(ys, func(a, b int) bool { return ys[a] < ys[b] })
	k := 0
	for i, y := range ys {
		if i == 0 || y != ys[k-1] {
			ys[k] = y
			k++
		}
	}
	ys = ys[:k]
	order := make([]int, n)
	for i := range order {
		order[i] = i
	}
	sort.Slice(order, func(a, b int) bool {
		i, j := order[a], order[b]
		if xCoord[i] != xCoord[j] {
			return xCoord[i] < xCoord[j]
		}
		return yCoord[i] < yCoord[j]
	})
	tree := make([]int64, len(ys)+1)
	last := map[[2]int][2]int64{}
	best := int64(-1)
	found := false
	for start := 0; start < n; {
		x := xCoord[order[start]]
		end := start
		for end < n && xCoord[order[end]] == x {
			end++
		}
		column := make([]int, 0, end-start)
		for _, i := range order[start:end] {
			y := yCoord[i]
			column = append(column, sort.Search(len(ys), func(j int) bool { return ys[j] >= y }))
		}
		for k := 1; k < len(column); k++ {
			lo, hi := column[k-1], column[k]
			if got, ok := last[[2]int{lo, hi}]; ok {
				if below(tree, hi+1)-below(tree, lo) == got[1] {
					area := (x - got[0]) * (ys[hi] - ys[lo])
					if !found || area > best {
						best = area
						found = true
					}
				}
			}
		}
		for _, rank := range column {
			add(tree, rank)
		}
		for k := 1; k < len(column); k++ {
			lo, hi := column[k-1], column[k]
			last[[2]int{lo, hi}] = [2]int64{x, below(tree, hi+1) - below(tree, lo)}
		}
		start = end
	}
	return best
}

// ---- the bench --------------------------------------------------------

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 2 * 10^5 points, the constraints' most, a fifth of the places on a
	// 1000 by 1000 lattice 80000 apart, drawn once; then 5 rounds, the
	// r-th moving one point off the lattice to a y of its own and
	// answering again
	seed := int64(3382)
	n := 200000
	seen := map[[2]int64]bool{}
	xs := []int64{}
	ys := []int64{}
	for len(xs) < n {
		a := nextRandom(&seed) % 1000 * 80000
		b := nextRandom(&seed) % 1000 * 80000
		if !seen[[2]int64{a, b}] {
			seen[[2]int64{a, b}] = true
			xs = append(xs, a)
			ys = append(ys, b)
		}
	}
	var total, check int64
	for r := int64(0); r < 5; r++ {
		i := (7919*r + total%1000) % int64(n)
		ys[i] = ys[i]/80000*80000 + 1 + r
		got := maxRectangleArea(xs, ys)
		total += got
		check = (check*31 + got%1000000007 + 1) % 1000000007
	}
	fmt.Printf("5 rounds over 200000 points: sum %d, checksum %d\n", total, check)
}
