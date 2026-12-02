// LeetCode #1928: Minimum Cost to Reach Destination in Time -- bench: the ★
// arm over 20 maps of 1000 cities and 1000 roads built once, 100 calls
package main

import (
	"fmt"
	"math"
)

func minCost(maxTime int64, edges [][]int64, fees []int64) int64 {
	n := int64(len(fees))
	none := int64(math.MaxInt64)
	cost := make([][]int64, maxTime+1)
	for t := range cost {
		cost[t] = make([]int64, n)
		for v := range cost[t] {
			cost[t][v] = none
		}
	}
	cost[0][0] = fees[0]
	for t := int64(1); t <= maxTime; t++ {
		for _, e := range edges {
			x, y, time := e[0], e[1], e[2]
			if time <= t {
				if cost[t-time][x] != none && cost[t-time][x]+fees[y] < cost[t][y] {
					cost[t][y] = cost[t-time][x] + fees[y]
				}
				if cost[t-time][y] != none && cost[t-time][y]+fees[x] < cost[t][x] {
					cost[t][x] = cost[t-time][y] + fees[x]
				}
			}
		}
	}
	best := none
	for t := int64(0); t <= maxTime; t++ {
		if cost[t][n-1] < best {
			best = cost[t][n-1]
		}
	}
	if best == none {
		return -1
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func mapOf(seed *int64) [][]int64 {
	list := [][]int64{}
	for v := int64(1); v < 1000; v++ {
		u := nextRandom(seed) % v
		list = append(list, []int64{v, u, 1 + nextRandom(seed)%10})
	}
	x := nextRandom(seed) % 1000
	y := (x + 1 + nextRandom(seed)%999) % 1000
	list = append(list, []int64{x, y, 1 + nextRandom(seed)%10})
	return list
}

func main() {
	seed := int64(1928)
	maps := [][][]int64{}
	fees := [][]int64{}
	for k := 0; k < 20; k++ {
		maps = append(maps, mapOf(&seed))
		f := make([]int64, 1000)
		for v := range f {
			f[v] = 1 + nextRandom(&seed)%1000
		}
		fees = append(fees, f)
	}
	check := int64(0)
	for i := int64(0); i < 100; i++ {
		k := (check + i) % 20
		maxTime := 500 + (check+7*i)%501
		got := minCost(maxTime, maps[k], fees[k])
		check = (check*31 + got + 2) % 1000000007
	}
	fmt.Printf("100 calls: checksum %d\n", check)
}
