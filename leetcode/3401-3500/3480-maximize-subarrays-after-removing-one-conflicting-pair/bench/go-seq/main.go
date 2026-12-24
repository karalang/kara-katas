// LeetCode #3480 bench -- Go: the star arm (bucket
// normalised pairs by smaller end, sweep the left end
// right to left maintaining the smallest and second-
// smallest larger ends, base count plus the largest
// per-pair removal credit) on 50 random instances of
// n = 30000 with m = 60000 = 2n pairs from the LCG
// (each pair two distinct values in 1..n: a drawn
// first, then b in 1..n-1 shifted past a). The
// checksum folds in each answer.
package main

import "fmt"

func maxSubarrays(n int64, conflictingPairs [][]int64) int64 {
	m := len(conflictingPairs)
	buckets := make([][][2]int64, n+2)
	for id := 0; id < m; id++ {
		x := conflictingPairs[id][0]
		y := conflictingPairs[id][1]
		lo, hi := x, y
		if y < x {
			lo, hi = y, x
		}
		buckets[lo] = append(buckets[lo], [2]int64{hi, int64(id)})
	}
	credit := make([]int64, m)
	b1, b2 := n+1, n+1
	var id1 int64 = -1
	var base int64
	for l := n; l >= 1; l-- {
		for _, e := range buckets[l] {
			b, id := e[0], e[1]
			if b < b1 {
				b2 = b1
				b1 = b
				id1 = id
			} else if b < b2 {
				b2 = b
			}
		}
		cap1 := b1
		if cap1 > n+1 {
			cap1 = n + 1
		}
		base += cap1 - l
		if id1 >= 0 {
			cap2 := b2
			if cap2 > n+1 {
				cap2 = n + 1
			}
			credit[id1] += cap2 - cap1
		}
	}
	var best int64
	for _, c := range credit {
		if c > best {
			best = c
		}
	}
	return base + best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3480
	var check int64
	for c := 0; c < 50; c++ {
		pairs := make([][]int64, 0, 60000)
		for i := 0; i < 60000; i++ {
			a := 1 + nextRandom(&seed)%30000
			b := 1 + nextRandom(&seed)%29999
			if b >= a {
				b++
			}
			pairs = append(pairs, []int64{a, b})
		}
		check = (check*131 + maxSubarrays(30000, pairs)) % 1000000007
	}
	fmt.Printf("50 random cases: checksum %d\n", check)
}
