// LeetCode #2577: Minimum Time to Visit a Cell In a Grid -- the ★ arm's
// Dijkstra, benched; mirrors visit.kara. container/heap of (time, row,
// column), ordered as the tuples are.
package main

import (
	"container/heap"
	"fmt"
	"math"
)

type entry struct{ t, r, c int64 }

type minHeap []entry

func (h minHeap) Len() int { return len(h) }
func (h minHeap) Less(i, j int) bool {
	if h[i].t != h[j].t {
		return h[i].t < h[j].t
	}
	if h[i].r != h[j].r {
		return h[i].r < h[j].r
	}
	return h[i].c < h[j].c
}
func (h minHeap) Swap(i, j int) { h[i], h[j] = h[j], h[i] }
func (h *minHeap) Push(x any)   { *h = append(*h, x.(entry)) }
func (h *minHeap) Pop() any {
	old := *h
	e := old[len(old)-1]
	*h = old[:len(old)-1]
	return e
}

func minimumTime(grid [][]int64) int64 {
	if grid[0][1] > 1 && grid[1][0] > 1 {
		return -1
	}
	m, n := int64(len(grid)), int64(len(grid[0]))
	best := make([][]int64, m)
	for r := range best {
		best[r] = make([]int64, n)
		for c := range best[r] {
			best[r][c] = math.MaxInt64
		}
	}
	h := &minHeap{}
	best[0][0] = 0
	heap.Push(h, entry{0, 0, 0})
	dirs := [4][2]int64{{0, 1}, {1, 0}, {0, -1}, {-1, 0}}
	for h.Len() > 0 {
		e := heap.Pop(h).(entry)
		if e.r == m-1 && e.c == n-1 {
			return e.t
		}
		if e.t > best[e.r][e.c] {
			continue
		}
		for _, d := range dirs {
			nr, nc := e.r+d[0], e.c+d[1]
			if nr < 0 || nr >= m || nc < 0 || nc >= n {
				continue
			}
			arrive := e.t + 1
			if arrive < grid[nr][nc] {
				arrive = grid[nr][nc] + (grid[nr][nc]-arrive)%2
			}
			if arrive < best[nr][nc] {
				best[nr][nc] = arrive
				heap.Push(h, entry{arrive, nr, nc})
			}
		}
	}
	return -1
}

var seed int64 = 2577

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	grids := make([][][]int64, 10)
	for g := range grids {
		grids[g] = make([][]int64, 200)
		for r := range grids[g] {
			grids[g][r] = make([]int64, 200)
			for c := range grids[g][r] {
				grids[g][r][c] = nextRandom() % 2001
			}
		}
		grids[g][0][0] = 0
		grids[g][0][1] = 1
	}
	count := int64(len(grids))
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		for g := range grids {
			r := nextRandom() % 200
			c := nextRandom() % 200
			if r+c > 1 {
				grids[g][r][c] = nextRandom() % 2001
			}
		}
		start := check % count
		for i := int64(0); i < count; i++ {
			check = (check*31 + minimumTime(grids[(start+i)%count]) + pass) % 1000000007
		}
	}
	fmt.Printf("10 passes over 10 grids of 200 by 200: checksum %d\n", check)
}
