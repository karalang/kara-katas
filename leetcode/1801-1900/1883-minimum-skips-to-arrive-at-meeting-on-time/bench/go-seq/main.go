// LeetCode #1883: Minimum Skips to Arrive at Meeting On Time -- the bench in
// Go: the same ★ algorithm and workload as min_skips.kara.
package main

import (
	"fmt"
	"math"
)

var seed int64 = 1883

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func minSkips(dist []int64, speed, hoursBefore int64) int64 {
	n := len(dist)
	best := make([][]int64, n+1)
	for i := range best {
		best[i] = make([]int64, n+1)
		for j := range best[i] {
			best[i][j] = math.MaxInt64
		}
	}
	best[0][0] = 0
	for i := 0; i < n; i++ {
		for j := 0; j < i+1; j++ {
			if best[i][j] == math.MaxInt64 {
				continue
			}
			arrive := best[i][j] + dist[i]
			rested := arrive
			if i+1 != n {
				rested = (arrive + speed - 1) / speed * speed
			}
			best[i+1][j] = min(best[i+1][j], rested)
			best[i+1][j+1] = min(best[i+1][j+1], arrive)
		}
	}
	for j := 0; j < n+1; j++ {
		if best[n][j] <= hoursBefore*speed {
			return int64(j)
		}
	}
	return -1
}

func main() {
	type c struct {
		dist         []int64
		speed, hours int64
	}
	cases := make([]c, 0, 20)
	for k := 0; k < 20; k++ {
		dist := make([]int64, 1000)
		var total int64
		for i := range dist {
			dist[i] = 1 + nextRandom()%100000
			total += dist[i]
		}
		speed := 1 + nextRandom()%1000
		hours := total/speed + 1 + nextRandom()%1000
		cases = append(cases, c{dist, speed, hours})
	}
	var check int64
	for call := int64(0); call < 100; call++ {
		k := cases[(check*7+call)%20]
		r := minSkips(k.dist, k.speed, k.hours)
		check = (check*31 + r + 2) % 1000000007
	}
	fmt.Printf("100 calls: checksum %d\n", check)
}
