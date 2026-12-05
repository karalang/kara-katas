// LeetCode #1478: Allocate Mailboxes -- bench, Go mirror of
// min_distance.kara
package main

import (
	"fmt"
	"math"
	"slices"
)

func minDistance(houses []int32, k int32) int32 {
	h := slices.Clone(houses)
	slices.Sort(h)
	n := len(h)
	cost := make([][]int32, n)
	for i := range cost {
		cost[i] = make([]int32, n)
	}
	for length := 2; length <= n; length++ {
		for i := 0; i <= n-length; i++ {
			j := i + length - 1
			var inner int32
			if length > 2 {
				inner = cost[i+1][j-1]
			}
			cost[i][j] = inner + h[j] - h[i]
		}
	}
	far := int32(math.MaxInt32)
	best := make([]int32, n+1)
	for j := range best {
		best[j] = far
	}
	best[0] = 0
	for c := int32(0); c < k; c++ {
		next := make([]int32, n+1)
		for j := range next {
			next[j] = far
		}
		next[0] = 0
		for j := 1; j <= n; j++ {
			for i := 0; i < j; i++ {
				if best[i] < far {
					next[j] = min(next[j], best[i]+cost[i][j-1])
				}
			}
		}
		best = next
	}
	return best[n]
}

var seed int64 = 1478

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	taken := make([]bool, 10001)
	houses := make([]int32, 0, 100)
	for len(houses) < 100 {
		p := 1 + nextRandom()%10000
		if !taken[p] {
			taken[p] = true
			houses = append(houses, int32(p))
		}
	}
	var check int64
	for pass := int64(0); pass < 500; pass++ {
		p := 1 + check%10000
		if !taken[p] {
			i := check % 100
			taken[houses[i]] = false
			taken[p] = true
			houses[i] = int32(p)
		}
		k := int32(1 + (check/100)%100)
		check = (check*31 + int64(minDistance(houses, k)) + pass) % 1000000007
	}
	fmt.Printf("500 passes over 100 houses: checksum %d\n", check)
}
