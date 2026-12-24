// LeetCode #3543 bench -- Go: the star arm
// (boolean (node, sum) DP iterated exactly
// k steps) on 80 DAGs generated in the
// loop from the LCG (seed 3543). Each case
// has n = 100: a backbone chain i -> i + 1
// whose weights 1..=10 are drawn first (so
// 20-edge walks certainly exist), then for
// each pair j >= i + 2 one draw, an edge
// i -> j when the draw is 0 mod 24, weight
// from the next draw -- about 300 edges,
// no duplicates, DAG by label order. The
// arm is asked k = 20, t = 600; generation
// is inside the timed region. The checksum
// folds in every answer as check =
// (check * 131 + got + 1) % 1000000007.
package main

import "fmt"

func maxWeight(n int64, edges [][3]int64,
	k int64, t int64) int64 {
	if k == 0 {
		return 0
	}
	width := t
	if 10*k+1 < width {
		width = 10*k + 1
	}
	cur := make([]bool, n*width)
	for node := int64(0); node < n; node++ {
		cur[node*width] = true
	}
	for step := int64(0); step < k; step++ {
		next := make([]bool, n*width)
		for _, e := range edges {
			u, v, w := e[0], e[1], e[2]
			for s := int64(0); s < width-w; s++ {
				if cur[u*width+s] {
					next[v*width+s+w] = true
				}
			}
		}
		cur = next
	}
	for s := width - 1; s >= 0; s-- {
		for node := int64(0); node < n; node++ {
			if cur[node*width+s] {
				return s
			}
		}
	}
	return -1
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var n int64 = 100
	var seed int64 = 3543
	var check int64
	for c := 0; c < 80; c++ {
		var edges [][3]int64
		for i := int64(0); i < n-1; i++ {
			w := 1 + nextRandom(&seed)%10
			edges = append(edges,
				[3]int64{i, i + 1, w})
		}
		for i := int64(0); i < n; i++ {
			for j := i + 2; j < n; j++ {
				if nextRandom(&seed)%24 == 0 {
					w := 1 + nextRandom(&seed)%10
					edges = append(edges,
						[3]int64{i, j, w})
				}
			}
		}
		got := maxWeight(n, edges, 20, 600)
		check = (check*131 + got + 1) % 1000000007
	}
	fmt.Printf("80 cases: checksum %d\n", check)
}
