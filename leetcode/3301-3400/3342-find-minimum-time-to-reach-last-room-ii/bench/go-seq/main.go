// LeetCode #3342 -- the bench in Go, the ★ arm, Dijkstra over the rooms:
// a container/heap of (time, row, column), smallest time first. Stepping into a
// neighbour waits until that room opens, then takes 1 second out of a
// room whose row and column add up to an even number and 2 out of an
// odd one. The first time the last room comes off the heap is the
// answer.
package main

import (
	"container/heap"
	"fmt"
	"math"
)

type entry struct{ time, r, c int64 }

type queue []entry

func (q queue) Len() int { return len(q) }
func (q queue) Less(i, j int) bool {
	if q[i].time != q[j].time {
		return q[i].time < q[j].time
	}
	if q[i].r != q[j].r {
		return q[i].r < q[j].r
	}
	return q[i].c < q[j].c
}
func (q queue) Swap(i, j int)       { q[i], q[j] = q[j], q[i] }
func (q *queue) Push(x interface{}) { *q = append(*q, x.(entry)) }
func (q *queue) Pop() interface{} {
	old := *q
	e := old[len(old)-1]
	*q = old[:len(old)-1]
	return e
}

func minTimeToReach(moveTime [][]int64) int64 {
	n := int64(len(moveTime))
	m := int64(len(moveTime[0]))
	best := make([][]int64, n)
	for i := range best {
		best[i] = make([]int64, m)
		for j := range best[i] {
			best[i][j] = math.MaxInt64
		}
	}
	best[0][0] = 0
	q := &queue{{0, 0, 0}}
	steps := [4][2]int64{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}
	for q.Len() > 0 {
		e := heap.Pop(q).(entry)
		if e.r == n-1 && e.c == m-1 {
			return e.time
		}
		if e.time > best[e.r][e.c] {
			continue
		}
		cost := int64(1)
		if (e.r+e.c)%2 == 1 {
			cost = 2
		}
		for _, s := range steps {
			nr, nc := e.r+s[0], e.c+s[1]
			if nr >= 0 && nr < n && nc >= 0 && nc < m {
				arrive := max(e.time, moveTime[nr][nc]) + cost
				if arrive < best[nr][nc] {
					best[nr][nc] = arrive
					heap.Push(q, entry{arrive, nr, nc})
				}
			}
		}
	}
	return best[n-1][m-1]
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func randomGrid(seed *int64, n, m int, top int64) [][]int64 {
	grid := make([][]int64, n)
	for i := range grid {
		grid[i] = make([]int64, m)
		for j := range grid[i] {
			grid[i][j] = nextRandom(seed) % (top + 1)
		}
	}
	return grid
}

func main() {
	// 20 grids of 300 by 300 rooms, all drawn before any is answered,
	// with times from 0 to a top of 0 to 9999
	seed := int64(3342)
	grids := [][][]int64{}
	for g := 0; g < 20; g++ {
		top := nextRandom(&seed) % 10000
		grids = append(grids, randomGrid(&seed, 300, 300, top))
	}
	var total, check int64
	for _, grid := range grids {
		time := minTimeToReach(grid)
		total += time
		check = (check*31 + time) % 1000000007
	}
	fmt.Printf("%d grids of 300 by 300: sum %d, checksum %d\n", len(grids), total, check)
}
