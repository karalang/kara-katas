// LeetCode #3391 bench -- Go: the star arm (flat
// []bool cells, per-layer counts, layers ranked as
// (count, x) pairs -- Go has no ordered set, so the
// ranking is a sorted slice maintained by
// remove-and-reinsert, and largestMatrix reads its
// last pair) on 150 random cases from the LCG: n = 32,
// 20000 set/unset calls each, largestMatrix folded
// into the checksum after every 64 calls and at the
// end. Generation is inside the timed region.
package main

import (
	"fmt"
	"sort"
)

type pair struct {
	count int64
	x     int64
}

type matrix3D struct {
	n      int64
	cells  []bool
	counts []int64
	ranked []pair
}

func newMatrix3D(n int64) *matrix3D {
	m := &matrix3D{
		n:      n,
		cells:  make([]bool, n*n*n),
		counts: make([]int64, n),
		ranked: make([]pair, n),
	}
	for x := int64(0); x < n; x++ {
		m.ranked[x] = pair{0, x}
	}
	return m
}

func (m *matrix3D) move(x, delta int64) {
	at := sort.Search(len(m.ranked), func(i int) bool {
		p := m.ranked[i]
		return p.count > m.counts[x] ||
			(p.count == m.counts[x] && p.x >= x)
	})
	m.ranked = append(m.ranked[:at], m.ranked[at+1:]...)
	m.counts[x] += delta
	into := sort.Search(len(m.ranked), func(i int) bool {
		p := m.ranked[i]
		return p.count > m.counts[x] ||
			(p.count == m.counts[x] && p.x > x)
	})
	m.ranked = append(m.ranked, pair{})
	copy(m.ranked[into+1:], m.ranked[into:])
	m.ranked[into] = pair{m.counts[x], x}
}

func (m *matrix3D) setCell(x, y, z int64) {
	at := (x*m.n+y)*m.n + z
	if !m.cells[at] {
		m.cells[at] = true
		m.move(x, 1)
	}
}

func (m *matrix3D) unsetCell(x, y, z int64) {
	at := (x*m.n+y)*m.n + z
	if m.cells[at] {
		m.cells[at] = false
		m.move(x, -1)
	}
}

func (m *matrix3D) largestMatrix() int64 {
	return m.ranked[len(m.ranked)-1].x
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func fold(check, value int64) int64 {
	return (check*131 + value + 1) % 1000000007
}

func main() {
	var seed int64 = 3391
	var check int64
	for c := 0; c < 150; c++ {
		matrix := newMatrix3D(32)
		for op := 0; op < 20000; op++ {
			r1 := nextRandom(&seed)
			r2 := nextRandom(&seed)
			x := (r1 / 2) % 32
			y := r2 % 32
			z := (r2 / 32) % 32
			if r1%2 == 0 {
				matrix.setCell(x, y, z)
			} else {
				matrix.unsetCell(x, y, z)
			}
			if op%64 == 63 {
				check = fold(check, matrix.largestMatrix())
			}
		}
		check = fold(check, matrix.largestMatrix())
	}
	fmt.Printf("150 random cases: checksum %d\n", check)
}
