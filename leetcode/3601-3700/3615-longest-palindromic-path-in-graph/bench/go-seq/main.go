// Bench for LeetCode #3615: the
// star arm on 100 queries, each
// n = 14 with labels over
// {a, b, c, d} and each pair an
// edge with probability 35/100,
// generated in the loop from the
// LCG seeded 3615 -- state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state /
// 65536 -- continuing across
// queries. Labels are drawn
// first (draw % 4), then one
// draw per pair i < j in order
// (edge when draw % 100 < 35).
// Generation is inside the timed
// region for every
// implementation. The sink folds
// every answer as check =
// (check * 131 + ans) %
// 1000000007 and prints
// "100 cases: checksum N".

package main

import "fmt"

func starPush(seen []bool, queue *[][3]int64,
	n, mask, u, v int64) {
	x := u
	y := v
	if v < u {
		x = v
		y = u
	}
	idx := (mask*n + x) * n + y
	if !seen[idx] {
		seen[idx] = true
		*queue = append(*queue,
			[3]int64{mask, x, y})
	}
}

func maxLen(n int64, edges [][2]int64,
	label []byte) int64 {
	if n < 1 {
		return 0
	}
	adj := make([][]int64, n)
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]], e[1])
		adj[e[1]] = append(adj[e[1]], e[0])
	}
	total := int64(1) << n
	seen := make([]bool, total*n*n)
	var queue [][3]int64
	for u := int64(0); u < n; u++ {
		starPush(seen, &queue, n,
			int64(1)<<u, u, u)
	}
	for _, e := range edges {
		if label[e[0]] == label[e[1]] {
			starPush(seen, &queue, n,
				(int64(1)<<e[0])|
					(int64(1)<<e[1]),
				e[0], e[1])
		}
	}
	var ans int64 = 1
	for head := 0; head < len(queue); head++ {
		mask := queue[head][0]
		u := queue[head][1]
		v := queue[head][2]
		var pc int64
		for i := int64(0); i < n; i++ {
			if mask&(int64(1)<<i) != 0 {
				pc++
			}
		}
		if pc > ans {
			ans = pc
		}
		for _, a := range adj[u] {
			if mask&(int64(1)<<a) != 0 {
				continue
			}
			for _, b := range adj[v] {
				if b != a &&
					mask&(int64(1)<<b) == 0 &&
					label[a] == label[b] {
					starPush(seen, &queue, n,
						mask|(int64(1)<<a)|
							(int64(1)<<b),
						a, b)
				}
			}
		}
	}
	return ans
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	var state int64 = 3615
	var check int64
	for q := 0; q < 100; q++ {
		var n int64 = 14
		label := make([]byte, 0, n)
		for i := int64(0); i < n; i++ {
			label = append(label,
				byte('a'+nextRandom(&state)%4))
		}
		var edges [][2]int64
		for i := int64(0); i < n; i++ {
			for j := i + 1; j < n; j++ {
				if nextRandom(&state)%100 < 35 {
					edges = append(edges,
						[2]int64{i, j})
				}
			}
		}
		check = (check*131 +
			maxLen(n, edges, label)) %
			1000000007
	}
	fmt.Printf("100 cases: checksum %d\n",
		check)
}
