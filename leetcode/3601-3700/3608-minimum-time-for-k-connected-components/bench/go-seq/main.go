// Bench for LeetCode #3608: the
// star arm on 8 cases generated in
// the loop. Each case has n =
// 20000 nodes and m = 30000 edges
// drawn from the LCG seeded 3608
// -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state
// / 65536 -- continuing across
// cases. First k is drawn uniform
// in 1..n. Then each edge draws u
// and v uniform in 0..n-1 and a
// time 1 + (draw * 32768 + draw) %
// 1000000000, two draws, so times
// lie in 1..1000000000.
// Generation is inside the timed
// region for every implementation.
// The sink folds every answer as
// check = (check * 131 + ans) %
// 1000000007 and prints "8 cases:
// checksum N".

package main

import (
	"fmt"
	"sort"
)

func starFind(parent []int64, x int64) int64 {
	for parent[x] != x {
		parent[x] = parent[parent[x]]
		x = parent[x]
	}
	return x
}

func minTime(n int64, edges [][]int64,
	k int64) int64 {
	if n <= 0 || k <= 1 {
		return 0
	}
	target := k
	if target > n {
		target = n
	}
	var sorted [][]int64
	for _, e := range edges {
		u := e[0]
		v := e[1]
		if u >= 0 && u < n && v >= 0 &&
			v < n && u != v {
			sorted = append(sorted,
				[]int64{u, v, e[2]})
		}
	}
	sort.Slice(sorted, func(a, b int) bool {
		return sorted[a][2] > sorted[b][2]
	})
	parent := make([]int64, n)
	for i := range parent {
		parent[i] = int64(i)
	}
	size := make([]int64, n)
	for i := range size {
		size[i] = 1
	}
	comps := n
	i := 0
	for i < len(sorted) {
		t := sorted[i][2]
		j := i
		for j < len(sorted) &&
			sorted[j][2] == t {
			ru := starFind(parent,
				sorted[j][0])
			rv := starFind(parent,
				sorted[j][1])
			if ru != rv {
				if size[ru] < size[rv] {
					parent[ru] = rv
					size[rv] += size[ru]
				} else {
					parent[rv] = ru
					size[ru] += size[rv]
				}
				comps--
			}
			j++
		}
		i = j
		if comps < target {
			if t < 0 {
				return 0
			}
			return t
		}
	}
	return 0
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	n := int64(20000)
	m := int64(30000)
	state := int64(3608)
	var check int64
	for c := 0; c < 8; c++ {
		k := 1 + nextRandom(&state)%n
		var edges [][]int64
		for e := int64(0); e < m; e++ {
			u := nextRandom(&state) % n
			v := nextRandom(&state) % n
			hi := nextRandom(&state)
			lo := nextRandom(&state)
			edges = append(edges,
				[]int64{u, v,
					1 + (hi*32768+lo)%1000000000})
		}
		ans := minTime(n, edges, k)
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("8 cases: checksum %d\n", check)
}
