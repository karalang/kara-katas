// LeetCode #2959: Number of Possible Sets of Closing Branches -- Go
// mirror of branches.kara (★): every set of branches kept, as a bitmask,
// and Floyd-Warshall over the roads between kept branches.
package main

import (
	"fmt"
	"math"
)

func numberOfSets(n int, maxDistance int64, roads [][3]int64) int64 {
	far := int64(math.MaxInt64 / 4)
	var count int64
	for mask := 0; mask < 1<<n; mask++ {
		kept := func(b int) bool { return (mask>>b)&1 == 1 }
		dist := make([][]int64, n)
		for i := range dist {
			dist[i] = make([]int64, n)
			for j := range dist[i] {
				dist[i][j] = far
			}
			dist[i][i] = 0
		}
		for _, r := range roads {
			u, v, w := int(r[0]), int(r[1]), r[2]
			if kept(u) && kept(v) && w < dist[u][v] {
				dist[u][v] = w
				dist[v][u] = w
			}
		}
		for via := 0; via < n; via++ {
			if !kept(via) {
				continue
			}
			for i := 0; i < n; i++ {
				for j := 0; j < n; j++ {
					if dist[i][via]+dist[via][j] < dist[i][j] {
						dist[i][j] = dist[i][via] + dist[via][j]
					}
				}
			}
		}
		fits := true
		for i := 0; i < n; i++ {
			for j := 0; j < n; j++ {
				if kept(i) && kept(j) && dist[i][j] > maxDistance {
					fits = false
				}
			}
		}
		if fits {
			count++
		}
	}
	return count
}

var seed int64 = 2959

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 100, 2
	roads := make([][][3]int64, count)
	limits := make([]int64, count)
	for c := 0; c < count; c++ {
		roads[c] = make([][3]int64, 30)
		for r := range roads[c] {
			u := nextRandom() % 10
			v := (u + 1 + nextRandom()%9) % 10
			roads[c][r] = [3]int64{u, v, 1 + nextRandom()%1000}
		}
		limits[c] = nextRandom() % 3001
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := 0; c < count; c++ {
			check = (check*31 + numberOfSets(10, limits[c], roads[c]) + round) % 1000000007
		}
	}
	fmt.Printf("%d networks of 10 branches, %d rounds: checksum %d\n", count, rounds, check)
}
