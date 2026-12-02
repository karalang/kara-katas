// LeetCode #3161 -- the ★ arm in Go: the obstacles in order (a sorted
// slice with sort.Search and an insertion shift standing in for the
// SortedMap) with a sentinel at 0, and a max segment tree over the line
// holding at each obstacle the gap back to the one before it.
package main

import (
	"fmt"
	"sort"
)

func setGap(tree []int64, size, at, gap int64) {
	i := at + size
	tree[i] = gap
	for i > 1 {
		i /= 2
		tree[i] = max(tree[2*i], tree[2*i+1])
	}
}

func largestGap(tree []int64, size, last int64) int64 {
	lo, hi := size, last+size+1
	var best int64
	for lo < hi {
		if lo%2 == 1 {
			best = max(best, tree[lo])
			lo++
		}
		if hi%2 == 1 {
			hi--
			best = max(best, tree[hi])
		}
		lo /= 2
		hi /= 2
	}
	return best
}

func getResults(queries [][3]int64) []bool {
	var reach int64
	for _, q := range queries {
		reach = max(reach, q[1])
	}
	size := int64(1)
	for size <= reach {
		size *= 2
	}
	tree := make([]int64, 2*size)
	obstacles := []int64{0}
	var answer []bool
	for _, q := range queries {
		x := q[1]
		at := sort.Search(len(obstacles), func(i int) bool { return obstacles[i] > x })
		prev := obstacles[at-1]
		if q[0] == 1 {
			setGap(tree, size, x, x-prev)
			if at < len(obstacles) {
				setGap(tree, size, obstacles[at], obstacles[at]-x)
			}
			obstacles = append(obstacles, 0)
			copy(obstacles[at+1:], obstacles[at:])
			obstacles[at] = x
		} else {
			answer = append(answer, max(largestGap(tree, size, prev), x-prev) >= q[2])
		}
	}
	return answer
}

var seed int64 = 3161

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func draw(top int64) int64 {
	a := nextRandom()
	b := nextRandom()
	return (a*32768 + b) % top
}

func queriesFor(q int, reach, builds, widest int64) [][3]int64 {
	free := make([]int64, reach)
	for i := range free {
		free[i] = int64(i) + 1
	}
	for i := len(free) - 1; i >= 1; i-- {
		j := draw(int64(i) + 1)
		free[i], free[j] = free[j], free[i]
	}
	queries := make([][3]int64, 0, q)
	for k := 0; k < q; k++ {
		if k > 0 && len(free) > 0 && draw(builds) == 0 {
			queries = append(queries, [3]int64{1, free[len(free)-1], 0})
			free = free[:len(free)-1]
		} else {
			x := 1 + draw(reach)
			sz := 1 + draw(widest)
			queries = append(queries, [3]int64{2, x, sz})
		}
	}
	return queries
}

func main() {
	plans := [][2]int64{{3, 50000}, {4, 1000}, {8, 100}, {40, 10}}
	var cases [][][3]int64
	for _, p := range plans {
		cases = append(cases, queriesFor(150000, 50000, p[0], p[1]))
	}
	var fit, check int64
	for _, queries := range cases {
		for i, a := range getResults(queries) {
			if a {
				fit++
				check = (check*31 + int64(i) + 1) % 1000000007
			}
		}
	}
	fmt.Printf("4 runs of 150000 queries: %d fit, checksum %d\n", fit, check)
}
