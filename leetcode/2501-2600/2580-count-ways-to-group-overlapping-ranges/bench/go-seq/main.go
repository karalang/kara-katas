// LeetCode #2580: Count Ways to Group Overlapping Ranges -- the ★ arm's
// sweep over the ranges sorted by start, benched; mirrors groups.kara.
package main

import (
	"fmt"
	"sort"
)

const mod = 1000000007

type rng struct{ start, end int64 }

func countWays(ranges []rng) int64 {
	sorted := append([]rng(nil), ranges...)
	sort.Slice(sorted, func(a, b int) bool {
		if sorted[a].start != sorted[b].start {
			return sorted[a].start < sorted[b].start
		}
		return sorted[a].end < sorted[b].end
	})
	var ways int64 = 1
	var reach int64 = -1
	for _, r := range sorted {
		if r.start > reach {
			ways = ways * 2 % mod
		}
		if r.end > reach {
			reach = r.end
		}
	}
	return ways
}

var seed int64 = 2580

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func draw() rng {
	hi := nextRandom()
	start := (hi*32768 + nextRandom()) % 1000000000
	end := start + nextRandom()*32768%20000
	if end > 1000000000 {
		end = 1000000000
	}
	return rng{start, end}
}

func main() {
	sets := make([][]rng, 20)
	for s := range sets {
		sets[s] = make([]rng, 50000)
		for i := range sets[s] {
			sets[s][i] = draw()
		}
	}
	count := int64(len(sets))
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		for s := range sets {
			at := nextRandom() % 50000
			sets[s][at] = draw()
		}
		start := check % count
		for i := int64(0); i < count; i++ {
			check = (check*31 + countWays(sets[(start+i)%count]) + pass) % 1000000007
		}
	}
	fmt.Printf("10 passes over 20 sets of 50000 ranges: checksum %d\n", check)
}
